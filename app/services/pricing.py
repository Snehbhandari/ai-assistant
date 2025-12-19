def calculate_price(sq_ft: int, plan: str = "basic") -> float:
    """
    Mock pricing engine.
    Example: 
    - Basic: $0.01 per sq ft
    - Premium: $0.02 per sq ft
    """
    rates = {
        "basic": 0.01,
        "premium": 0.02,
        "platinum": 0.03
    }
    
    rate = rates.get(plan.lower(), 0.01)
    return round(sq_ft * rate, 2)
