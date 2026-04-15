def process_order(order):
    if order["total"] > 1000:
        order["priority"] = "high"
    else:
        order["priority"] = "normal"
    
    return order