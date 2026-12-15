import torch

def flatten(A: torch.Tensor) -> torch.Tensor:
    """Row-major flatten via index arithmetic (no reshape/view/flatten)."""
    # Your code here
    h,w= A.shape

    idx= torch.arange(h*w)

    rows= idx//w
    cols= idx%w
    return A[rows,cols]
    pass