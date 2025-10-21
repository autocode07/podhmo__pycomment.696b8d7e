import typing as t
import sys
import re
from .langhelpers import PushBackIterator
from . import COMMENT_MARKER, STDOUT_HEADER_MARKER


def emit(
    rf: t.Iterable[str],
    *,
    result_map: t.Dict[str, t.List[str]],
    rest: t.List[str],
    out: t.IO = sys.stdout
) -> None:
    i = 0  # xxx
    rx = re.compile(COMMENT_MARKER + ".*$")
    itr = PushBackIterator(enumerate(rf, 1))
    for lineno, line in itr:
        if line.rstrip() == STDOUT_HEADER_MARKER:
            break

        m = rx.search(line)
        k = str(lineno)

    if rest:
        print(STDOUT_HEADER_MARKER, file=out)
        for line in rest:
            print("# >>", line, file=out)
