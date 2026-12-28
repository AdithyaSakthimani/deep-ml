def encode(color, all_colors):
    res = []
    for c in all_colors : 
        if c == color : 
            res.append(1)
        else : 
            res.append(0)
    return res 