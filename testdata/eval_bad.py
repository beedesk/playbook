import builtins


def run(source, filename):
    eval(source)
    exec(source)
    compile(source, filename, "exec")
    eval("1 + " + source)
    exec("value = {}".format(source))
    compile(f"value = {source}", filename, "exec")
    builtins.eval(source)
    builtins.exec(source)
    builtins.compile(source, filename, "exec")
