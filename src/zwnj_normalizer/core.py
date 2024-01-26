from __future__ import annotations

import re
from dataclasses import dataclass
from functools import lru_cache

ZWNJ = "‌"
HALF_SPACE = ZWNJ


class NormalizationError(Exception):
    pass


@dataclass(frozen=True)
