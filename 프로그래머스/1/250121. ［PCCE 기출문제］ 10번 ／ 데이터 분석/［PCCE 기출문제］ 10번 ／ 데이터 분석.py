def solution(data, ext, val_ext, sort_by):
    d = {"code": 0, "date": 1, "maximum": 2, "remain": 3}
    
    data = [data[i] for i in range(len(data)) if data[i][d[ext]]<val_ext]
    data = sorted(data, key=lambda data: data[d[sort_by]])
    
    return data