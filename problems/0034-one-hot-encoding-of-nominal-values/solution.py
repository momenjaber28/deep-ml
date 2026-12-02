import torch
from typing import Optional
import torch.nn.functional as F
def to_categorical(x: torch.Tensor, n_col: Optional[int] = None) -> torch.Tensor:
    """
    Perform one-hot encoding on a 1D integer tensor `x`. If `n_col` is not provided, infer it from the max value in `x`.
    """
    # Hint: You can use torch.nn.functional.one_hot
    if n_col == None:
     return F.one_hot(x,num_classes=max(x)+1)
    else: return F.one_hot(x,num_classes=n_col)

    pass
