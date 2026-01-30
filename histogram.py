def histogram(points, bins):
    n = len(points)
    k = len(bins)

    if k == 0:
        return []
    if n == 0:
        return [0.0] * k

    counts = [0] * k
    i = 0

    for j, (a, b) in enumerate(bins):
        while i < n and points[i] < a:
            i += 1
        while i < n and points[i] < b:
            counts[j] += 1
            i += 1

    result = []
    for j, (a, b) in enumerate(bins):
        result.append(counts[j] / (n * (b - a)))

    return result













