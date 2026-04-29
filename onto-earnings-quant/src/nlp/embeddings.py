from __future__ import annotations

import numpy as np


def cheap_embedding(text: str, dim: int = 64) -> np.ndarray:
    vec = np.zeros(dim)
    for i, b in enumerate(text.encode("utf-8")):
        vec[i % dim] += b
    norm = np.linalg.norm(vec)
    return vec / norm if norm else vec
