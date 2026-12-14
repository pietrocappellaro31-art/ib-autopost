"""Numbers check: sb-stop-gpa (stop doing this: rounding a 3.43 GPA up to 3.5)."""
from decimal import Decimal, ROUND_HALF_UP

from _common import house


def one_decimal(gpa):
    """Standard (half up) rounding to one decimal, as Duke Economics describes it."""
    return Decimal(gpa).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)


assert one_decimal("3.43") == Decimal("3.4")    # lines 1, 5: 3.43 is never 3.5
assert one_decimal("3.42") == Decimal("3.4")    # line 4: Duke's own example
assert one_decimal("3.46") == Decimal("3.5")    # line 5
assert one_decimal("3.45") == Decimal("3.5")    # bonus: half up takes the 5 up
assert Decimal("3.71") > Decimal("3.43")        # line 6: the invented major GPA is higher than the cumulative
house("sb-stop-gpa", "stop-doing")
