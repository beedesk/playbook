def work():
    return 1


def specific():
    try:
        work()
    except ValueError:
        pass


def reraised():
    try:
        work()
    except Exception:
        raise


def logged(log):
    try:
        work()
    except Exception as exc:
        log(exc)
        pass


def named_continue():
    while True:
        try:
            work()
        except ValueError:
            continue
        break
