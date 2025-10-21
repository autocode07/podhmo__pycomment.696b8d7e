import typing as t
import contextlib
from collections import namedtuple
from io import StringIO
from . import SEP_MARKER

CaptureResult = namedtuple("CaptureResult", "comments, stdout")


def capture(code: str, *, g: t.Optional[t.IO] = None):
    o = StringIO()
    with contextlib.redirect_stdout(o):
        g = g or {"__name__": "exec"}
        exec(code, g)

    result_map = {}
    rest = []

    reading = False
    buf = None
    lineno = None

    lines = o.getvalue().splitlines()
    return CaptureResult(comments=result_map, stdout=rest)
