"""Public OSS settlement window harness."""

ERR_WINDOW_CLOSED = "ErrSettlementWindowClosed"

def ExecuteSettlementCapture(window_open: bool) -> str:
    return "OK" if window_open else ERR_WINDOW_CLOSED
