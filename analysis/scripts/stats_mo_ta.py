#!/usr/bin/env python3
"""Thống kê mô tả dùng chung cho bảng kết quả.

Làm tròn nửa lên. KTC 95% một tỷ lệ (Wilson) và một trung vị
(khoảng nhị thức theo thống kê thứ tự). Không kiểm định so sánh.
"""

from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP

import numpy as np
from scipy.stats import binom
from statsmodels.stats.proportion import proportion_confint

WILSON_NAME = "Wilson"
MEDIAN_CI_NAME = "khoảng nhị thức theo thống kê thứ tự"


def round_half_up(x: float, digits: int = 1) -> Decimal:
    q = Decimal("1").scaleb(-digits)
    # Dùng format cố định để tránh làm tròn nhị phân của str(float).
    return Decimal(format(float(x), ".12f")).quantize(q, rounding=ROUND_HALF_UP)


def vn_num(x: float, digits: int = 1) -> str:
    if digits == 0:
        n = int(Decimal(str(float(x))).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
        return str(n)
    return f"{round_half_up(x, digits):.{digits}f}".replace(".", ",")


def pct(k: int, n: int) -> str:
    if n == 0:
        return "—"
    return vn_num(100.0 * k / n)


def n_mau(k: int, n: int) -> str:
    return f"{k}/{n}"


def wilson_ci(k: int, n: int) -> tuple[float, float] | None:
    if n <= 0:
        return None
    lo, hi = proportion_confint(k, n, alpha=0.05, method="wilson")
    return float(lo), float(hi)


def wilson_ci_pct(k: int, n: int) -> str:
    pair = wilson_ci(k, n)
    if pair is None:
        return "—"
    lo, hi = pair
    return f"{vn_num(100.0 * lo)}–{vn_num(100.0 * hi)}"


def median_ci_order(series) -> tuple[float, float] | None:
    """KTC 95% của trung vị bằng khoảng nhị thức trên thống kê thứ tự."""
    s = np.sort(np.asarray(series, dtype=float))
    n = int(s.size)
    if n < 2:
        return None
    # j lớn nhất (1-based) sao cho P(Bin(n, 0.5) <= j-1) <= 0.025
    j = 1
    for cand in range(1, n + 1):
        if float(binom.cdf(cand - 1, n, 0.5)) <= 0.025:
            j = cand
        else:
            break
    k = n - j + 1
    lo = float(s[j - 1])
    hi = float(s[k - 1])
    if lo > hi:
        lo, hi = hi, lo
    return lo, hi


def median_ci_text(series, digits: int = 1) -> str:
    pair = median_ci_order(series)
    if pair is None:
        return "—"
    lo, hi = pair
    return f"{vn_num(lo, digits)}–{vn_num(hi, digits)}"
