import torch

def sequence_mask(values: torch.Tensor, lengths: torch.Tensor) -> torch.Tensor:
    """Zero out positions at or beyond each row's length."""
    # Your code here
    idx= torch.arange(values.shape[1])
    return torch.where(lengths.reshape(-1,1)>idx,values,0)
    pass
