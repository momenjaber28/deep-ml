import math

def uncertainty(chances):
    # chances: one chance per outcome, adding up to 1
    # return how uncertain the outcome is (0 = you already know)
    result = 0

    for chance in chances:
        if chance == 0:
            continue
        else:
            result += -chance * math.log(chance, 2)

    return result
    pass
