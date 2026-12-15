import torch

def compute_partial_derivatives(func_name: str, point: tuple[float, ...]) -> torch.Tensor:
    """
    Compute partial derivatives of multivariable functions using PyTorch autograd.
    
    Args:
        func_name: Function identifier
            'poly2d': f(x,y) = x^2*y + x*y^2
            'exp_sum': f(x,y) = e^(x+y)
            'product_sin': f(x,y) = x*sin(y)
            'poly3d': f(x,y,z) = x^2*y + y*z^2
            'squared_error': f(x,y) = (x-y)^2
        point: Point (x, y) or (x, y, z) at which to evaluate
    
    Returns:
        Tensor of partial derivatives [df/dx, df/dy, ...] at point
    """
    # Your code here

    operations = {
    "poly2d": lambda x, y: x**2 * y + x * y**2,
    "exp_sum": lambda x, y: torch.exp(x + y),
    "product_sin": lambda x, y: x * torch.sin(y),
    "poly3d": lambda x, y, z: x**2 * y + y * z**2,
    "squared_error": lambda x, y: (x - y)**2
}
    inputs = tuple(
    torch.tensor(p, dtype=torch.float64, requires_grad=True)
    for p in point
    )
    
    
    result=  operations[func_name](*inputs)

    return (torch.autograd.grad(result, (inputs)))
    
    pass