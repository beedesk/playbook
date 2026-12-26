"""AST and comment checks for the playbook Python rules."""

from __future__ import annotations

import ast
import io
import re
import tokenize
from pathlib import PurePosixPath

from playbook_checks.config import PlaybookConfig

Finding = tuple[int, str, str]


def check_source(
    path: str,
    source: str,
    tree: ast.AST,
    config: PlaybookConfig,
) -> list[Finding]:
    """Return ``(line, rule id, fix message)`` hits for one parsed module."""
    found: list[Finding] = []
    if config.rule(_SQL).enabled:
        found.extend(_sql(tree))
    if config.rule(_SILENT).enabled:
        found.extend(_silent_except(tree))
    if config.rule(_SUPPRESSION).enabled:
        found.extend(_suppression(path, source, tree))
    if config.rule(_EVAL).enabled:
        found.extend(_eval_calls(tree))
    if config.rule(_ENV).enabled:
        found.extend(_env(path, tree, config))
    if config.rule(_LLM).enabled:
        found.extend(_llm(path, tree, config))
    if config.rule(_MODEL).enabled:
        found.extend(_model_ids(path, tree, config))
    return found


def _sql(tree: ast.AST) -> list[Finding]:
    found: list[Finding] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        name = _called_name(node.func)
        if name in {"execute", "executemany", "raw"}:
            slots = _call_slots(node, ("sql", "query", "operation", "raw_query"))
        elif name == "RawSQL":
            slots = _call_slots(node, ("sql",))
        elif name == "extra":
            slots = [kw.value for kw in node.keywords if kw.arg in {"where", "select"}]
        else:
            continue
        if any(_interpolated(slot) for slot in slots):
            found.append((node.lineno, _SQL, _SQL_MSG))
    return found


def _silent_except(tree: ast.AST) -> list[Finding]:
    found: list[Finding] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.ExceptHandler):
            continue
        kind = _handler_kind(node.type)
        if kind == "bare":
            found.append((node.lineno, _SILENT, _BARE_MSG))
        elif kind == "broad" and node.body and all(_silent_stmt(stmt) for stmt in node.body):
            found.append((node.lineno, _SILENT, _BROAD_MSG))
    return found


def _suppression(path: str, source: str, tree: ast.AST) -> list[Finding]:
    found = _comment_suppressions(path, source)
    bound = _imported_names(tree)
    for node in ast.walk(tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            continue
        for decorator in node.decorator_list:
            hit = _decorator_suppression(decorator, bound)
            if hit is not None:
                found.append(hit)
    return found


def _eval_calls(tree: ast.AST) -> list[Finding]:
    found: list[Finding] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and _dynamic_exec_name(node.func) and not _literal_source(node):
            found.append((node.lineno, _EVAL, _EVAL_MSG))
    return found


def _env(path: str, tree: ast.AST, config: PlaybookConfig) -> list[Finding]:
    if _path_allowed(path, config.rule(_ENV).allowed):
        return []
    os_names, direct_names = _env_aliases(tree)
    found: list[Finding] = []
    for node in ast.walk(tree):
        if _is_env_use(node, os_names, direct_names):
            found.append((node.lineno, _ENV, _ENV_MSG))
    return found


def _llm(path: str, tree: ast.AST, config: PlaybookConfig) -> list[Finding]:
    settings = config.rule(_LLM)
    if _path_allowed(path, settings.allowed):
        return []
    roots, constructed = _llm_aliases(tree, settings.sdks)
    found: list[Finding] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                prefix = _sdk_prefix(alias.name, settings.sdks)
                if prefix is not None:
                    found.append((node.lineno, _LLM, _llm_import_message(prefix)))
        elif isinstance(node, ast.ImportFrom) and node.module:
            prefix = _import_from_prefix(node, settings.sdks)
            if prefix is not None:
                found.append((node.lineno, _LLM, _llm_import_message(prefix)))
        elif isinstance(node, ast.Call) and _is_sdk_call(node.func, roots, constructed):
            found.append((node.lineno, _LLM, _LLM_CALL_MSG))
    return found


def _model_ids(path: str, tree: ast.AST, config: PlaybookConfig) -> list[Finding]:
    if _path_allowed(path, config.rule(_MODEL).allowed):
        return []
    found: list[Finding] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and _MODEL_RE.search(node.value):
            found.append((node.lineno, _MODEL, _MODEL_MSG))
    return found


def _called_name(func: ast.AST) -> str | None:
    if isinstance(func, ast.Name):
        return func.id
    if isinstance(func, ast.Attribute):
        return func.attr
    return None


def _call_slots(node: ast.Call, keywords: tuple[str, ...]) -> list[ast.AST]:
    slots: list[ast.AST] = []
    if node.args:
        slots.append(node.args[0])
    for keyword in node.keywords:
        if keyword.arg in keywords:
            slots.append(keyword.value)
    return slots


def _interpolated(node: ast.AST) -> bool:
    for child in _walk_expr(node):
        if isinstance(child, ast.JoinedStr):
            return True
        if isinstance(child, ast.BinOp) and isinstance(child.op, (ast.Add, ast.Mod)):
            return True
        if (
            isinstance(child, ast.Call)
            and isinstance(child.func, ast.Attribute)
            and child.func.attr == "format"
        ):
            return True
    return False


def _walk_expr(node: ast.AST):
    if isinstance(node, (ast.Lambda, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
        return
    yield node
    for child in ast.iter_child_nodes(node):
        yield from _walk_expr(child)


def _handler_kind(exc_type: ast.AST | None) -> str | None:
    if exc_type is None:
        return "bare"
    nodes = exc_type.elts if isinstance(exc_type, ast.Tuple) else [exc_type]
    names: list[str] = []
    for item in nodes:
        if isinstance(item, ast.Name):
            names.append(item.id)
        elif isinstance(item, ast.Attribute):
            names.append(item.attr)
        else:
            return None
    if "Exception" in names or "BaseException" in names:
        return "broad"
    return None


def _silent_stmt(stmt: ast.stmt) -> bool:
    if isinstance(stmt, (ast.Pass, ast.Continue)):
        return True
    return (
        isinstance(stmt, ast.Expr)
        and isinstance(stmt.value, ast.Constant)
        and stmt.value.value is Ellipsis
    )


def _comment_suppressions(path: str, source: str) -> list[Finding]:
    found: list[Finding] = []
    try:
        tokens = tokenize.generate_tokens(io.StringIO(source).readline)
        for token in tokens:
            if token.type != tokenize.COMMENT:
                continue
            found.extend(_comment_finding(token.string, token.start[0]))
    except tokenize.TokenError as exc:
        from playbook_checks import ScanError

        raise ScanError(path, 1, f"could not read comments: {exc}") from exc
    return found


def _comment_finding(text: str, line: int) -> list[Finding]:
    found: list[Finding] = []
    noqa = _NOQA_RE.search(text)
    if noqa is not None and _NOQA_OK.fullmatch(noqa.group("tail").rstrip()) is None:
        found.append((line, _SUPPRESSION, _NOQA_MSG))
    ignored = _TYPE_RE.search(text)
    if ignored is not None and _TYPE_OK.fullmatch(ignored.group("tail").rstrip()) is None:
        found.append((line, _SUPPRESSION, _TYPE_MSG))
    pragma = _PRAGMA_RE.search(text)
    if pragma is not None and _REASON_OK.fullmatch(pragma.group("tail").rstrip()) is None:
        found.append((line, _SUPPRESSION, _PRAGMA_MSG))
    return found


def _imported_names(tree: ast.AST) -> dict[str, str]:
    bound: dict[str, str] = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                local = alias.asname or alias.name.split(".")[0]
                bound[local] = alias.name if alias.asname else alias.name.split(".")[0]
        elif isinstance(node, ast.ImportFrom) and node.module:
            for alias in node.names:
                if alias.name == "*":
                    continue
                bound[alias.asname or alias.name] = f"{node.module}.{alias.name}"
    return bound


def _decorator_suppression(decorator: ast.AST, bound: dict[str, str]) -> Finding | None:
    call = decorator if isinstance(decorator, ast.Call) else None
    target = call.func if call is not None else decorator
    resolved = _resolve_name(target, bound)
    kind = _SKIP_TARGETS.get(resolved or "")
    if kind is None:
        return None
    if call is not None and _has_reason(call, kind):
        return None
    return (decorator.lineno, _SUPPRESSION, _DECORATOR_MSG)


def _resolve_name(node: ast.AST, bound: dict[str, str]) -> str | None:
    parts: list[str] = []
    current = node
    while isinstance(current, ast.Attribute):
        parts.append(current.attr)
        current = current.value
    if not isinstance(current, ast.Name):
        return None
    parts.append(current.id)
    parts.reverse()
    head = bound.get(parts[0])
    if head is None:
        return None
    if len(parts) == 1:
        return head
    return head + "." + ".".join(parts[1:])


def _has_reason(call: ast.Call, kind: str) -> bool:
    for keyword in call.keywords:
        if keyword.arg == "reason" and _reason_text(keyword.value):
            return True
    args = call.args if kind == "skip" else call.args[1:]
    return any(_reason_text(arg) for arg in args)


def _reason_text(node: ast.AST) -> bool:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return bool(node.value.strip())
    if isinstance(node, ast.JoinedStr):
        return bool(node.values)
    return isinstance(node, ast.Name)


def _dynamic_exec_name(func: ast.AST) -> str | None:
    if isinstance(func, ast.Name) and func.id in _DYNAMIC:
        return func.id
    if (
        isinstance(func, ast.Attribute)
        and func.attr in _DYNAMIC
        and isinstance(func.value, ast.Name)
        and func.value.id in {"builtins", "__builtins__"}
    ):
        return func.attr
    return None


def _literal_source(call: ast.Call) -> bool:
    if not call.args:
        return False
    arg = call.args[0]
    return isinstance(arg, ast.Constant) and isinstance(arg.value, (str, bytes))


def _env_aliases(tree: ast.AST) -> tuple[set[str], set[str]]:
    os_names: set[str] = set()
    direct: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "os":
                    os_names.add(alias.asname or "os")
                elif alias.name.startswith("os.") and alias.asname is None:
                    os_names.add("os")
        elif isinstance(node, ast.ImportFrom) and node.module == "os":
            for alias in node.names:
                local = alias.asname or alias.name
                if alias.name in {"environ", "getenv"}:
                    direct.add(local)
    return os_names, direct


def _is_env_use(node: ast.AST, os_names: set[str], direct_names: set[str]) -> bool:
    if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load) and node.id in direct_names:
        return True
    return (
        isinstance(node, ast.Attribute)
        and isinstance(node.value, ast.Name)
        and node.value.id in os_names
        and node.attr in {"environ", "getenv"}
    )


def _llm_aliases(
    tree: ast.AST,
    sdks: tuple[str, ...],
) -> tuple[dict[str, str], dict[str, str]]:
    roots: dict[str, str] = {}
    constructed: dict[str, str] = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                prefix = _sdk_prefix(alias.name, sdks)
                if prefix is None:
                    continue
                local = alias.asname or alias.name.split(".")[0]
                if alias.asname is None or alias.name == prefix or alias.name.startswith(prefix + "."):
                    roots[local] = prefix
        elif isinstance(node, ast.ImportFrom) and node.module:
            module_prefix = _sdk_prefix(node.module, sdks)
            for alias in node.names:
                if alias.name == "*":
                    continue
                local = alias.asname or alias.name
                if module_prefix is not None:
                    constructed[local] = module_prefix
                    continue
                child_prefix = _sdk_prefix(f"{node.module}.{alias.name}", sdks)
                if child_prefix is not None:
                    roots[local] = child_prefix
    return roots, constructed


def _is_sdk_call(func: ast.AST, roots: dict[str, str], constructed: dict[str, str]) -> bool:
    if isinstance(func, ast.Name):
        return func.id in constructed
    root = func
    while isinstance(root, ast.Attribute):
        root = root.value
    return isinstance(root, ast.Name) and root.id in roots


def _import_from_prefix(node: ast.ImportFrom, sdks: tuple[str, ...]) -> str | None:
    if not node.module:
        return None
    prefix = _sdk_prefix(node.module, sdks)
    if prefix is not None:
        return prefix
    for alias in node.names:
        if alias.name == "*":
            continue
        prefix = _sdk_prefix(f"{node.module}.{alias.name}", sdks)
        if prefix is not None:
            return prefix
    return None


def _sdk_prefix(module: str, sdks: tuple[str, ...]) -> str | None:
    for prefix in sdks:
        if module == prefix or module.startswith(prefix + "."):
            return prefix
    return None


def _llm_import_message(prefix: str) -> str:
    return f"Import {prefix} only in a configured gateway module. This file is not one of them."


def _path_allowed(path: str, patterns: tuple[str, ...]) -> bool:
    parts = PurePosixPath(path.replace("\\", "/")).parts
    for pattern in patterns:
        cleaned = pattern.replace("\\", "/").strip()
        if not cleaned:
            continue
        if cleaned.endswith("/"):
            directory = _pattern_parts(cleaned)
            if directory and _has_component_sequence(parts[:-1], directory):
                return True
            continue
        wanted = _pattern_parts(cleaned)
        if not wanted:
            continue
        if len(wanted) == 1:
            if parts and parts[-1] == wanted[0]:
                return True
            continue
        if len(parts) >= len(wanted) and parts[-len(wanted) :] == wanted:
            return True
    return False


def _pattern_parts(pattern: str) -> tuple[str, ...]:
    return tuple(part for part in PurePosixPath(pattern).parts if part not in {"/", "."})


def _has_component_sequence(parts: tuple[str, ...], wanted: tuple[str, ...]) -> bool:
    width = len(wanted)
    if width == 0 or width > len(parts):
        return False
    return any(parts[index : index + width] == wanted for index in range(len(parts) - width + 1))


_SQL = "PY-SQL-NO-INTERPOLATION"
_SILENT = "PY-NO-SILENT-EXCEPT"
_SUPPRESSION = "PY-SUPPRESSION-NEEDS-REASON"
_EVAL = "PY-NO-EVAL"
_ENV = "PY-ENV-IN-CONFIG-ONLY"
_LLM = "PY-LLM-GATEWAY-ONLY"
_MODEL = "PY-MODEL-NAME-REGISTRY"

_SQL_MSG = (
    "Use placeholders and pass values as params. Do not build this SQL with an "
    "f-string, % formatting, str.format, or + concatenation."
)
_BARE_MSG = "Name the exception you handle. A bare except also catches KeyboardInterrupt and SystemExit."
_BROAD_MSG = (
    "Do not swallow Exception or BaseException with only pass, ..., or continue. "
    "Handle the failure or re-raise."
)
_NOQA_MSG = "Name the code and give a reason, for example `# noqa: E501 -- layout keeps this line`."
_TYPE_MSG = (
    "Name the code and give a reason, for example "
    "`# type: ignore[attr-defined] -- field is set by the framework`."
)
_PRAGMA_MSG = "Give a reason, for example `# pragma: no cover -- this branch only runs in production`."
_DECORATOR_MSG = (
    'Pass a reason, for example `@pytest.mark.skip(reason="not ready")` '
    'or `@unittest.skip("not ready")`.'
)
_EVAL_MSG = (
    "Pass a string literal to eval, exec, or compile, or remove the call. "
    "A non-literal argument runs code that came from data."
)
_ENV_MSG = (
    "Read os.environ and os.getenv only in a configured module such as settings.py, "
    "a settings package, config.py, or conftest.py. Pass the value in from there."
)
_LLM_CALL_MSG = "Construct LLM clients only in a configured gateway module. This file is not one of them."
_MODEL_MSG = "Keep model id strings in a configured registry module. This file is not one of them."

_DYNAMIC = {"eval", "exec", "compile"}
_SKIP_TARGETS = {
    "pytest.mark.skip": "skip",
    "pytest.mark.skipif": "condition",
    "pytest.mark.xfail": "condition",
    "unittest.skip": "skip",
    "unittest.skipIf": "condition",
    "unittest.skipUnless": "condition",
}
_NOQA_RE = re.compile(r"#\s*noqa\b(?P<tail>[^\n]*)", re.IGNORECASE)
_TYPE_RE = re.compile(r"#\s*type:\s*ignore\b(?P<tail>[^\n]*)", re.IGNORECASE)
_PRAGMA_RE = re.compile(r"#\s*pragma:\s*no\s+cover\b(?P<tail>[^\n]*)", re.IGNORECASE)
_NOQA_OK = re.compile(
    r"^:\s*[A-Za-z][A-Za-z0-9]*(?:\s*,\s*[A-Za-z][A-Za-z0-9]*)*\s+--\s+\S.*$",
    re.DOTALL,
)
_TYPE_OK = re.compile(
    r"^\[\s*[A-Za-z][A-Za-z0-9_-]*(?:\s*,\s*[A-Za-z][A-Za-z0-9_-]*)*\s*\]\s+--\s+\S.*$",
    re.DOTALL,
)
_REASON_OK = re.compile(r"^\s+--\s+\S.*$", re.DOTALL)
_MODEL_RE = re.compile(
    r"(?<![A-Za-z0-9_])(?:"
    r"(?:gpt|claude|grok|gemini)-[A-Za-z0-9][A-Za-z0-9._-]*"
    r"|o[134](?:-[A-Za-z0-9][A-Za-z0-9._-]*)?"
    r")(?![A-Za-z0-9_])"
)
