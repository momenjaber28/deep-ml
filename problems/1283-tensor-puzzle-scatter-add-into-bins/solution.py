import torch
def scatter_add(values: torch.Tensor, indices: torch.Tensor, n_bins: int) -> torch.Tensor:
    """Sum values into bins given by indices (no Tensor.scatter_add)."""
    # Your code here
    bin_indicies= torch.arange(n_bins)


    positions=torch.where(bin_indicies==indices.reshape(-1,1),1,0 )
    
    return  values@ positions.to(torch.float)
    pass
