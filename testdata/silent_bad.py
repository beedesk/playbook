def work():
    return 1


def bare_handler():
    try:
        work()
    except:
        work()


def swallowed_exception():
    try:
        work()
    except Exception:
        pass


def swallowed_base():
    try:
        work()
    except BaseException:
        ...


def swallowed_continue():
    while True:
        try:
            work()
        except Exception:
            continue
        break


def swallowed_tuple():
    try:
        work()
    except (Exception, ValueError):
        pass
