import torch

def compute_chain_rule_gradient(functions: list[str], x: float) -> float:
    """
    Compute derivative of composite functions using chain rule.
    
    Args:
        functions: List of function names (applied right to left)
                  Available: 'square', 'sin', 'exp', 'log'
        x: Point at which to evaluate derivative
    
    Returns:
        Derivative value at x
    
    Example:
        ['sin', 'square'] represents sin(x²)
        ['exp', 'sin', 'square'] represents exp(sin(x²))
    """
    # Your code here
    operations = {
    "square": torch.square,
    "sin": torch.sin,
    "exp": torch.exp,
    "log": torch.log
        }

    x= torch.tensor(x, requires_grad=True)
    current_val= x
    for f in reversed(functions):
      current_val=  operations[f](current_val)


    return (torch.autograd.grad(current_val, x))[0].item()
    pass
