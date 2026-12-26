import builtins


def run():
    eval("1 + 1")
    exec("value = 1")
    compile("value = 1", "<memory>", "exec")
    builtins.eval("1 + 1")
    literal_eval("1")
