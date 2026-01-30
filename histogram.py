
def histogram(points, bins):
    width = bins[0][1] - bins[0][0]
    arr = []
    num_bins = len(bins)

    for i in range(num_bins):
        arr.append(0)

    for element in points:
        index = element//width
        arr[index]+=1

    for i in range(len(arr)):
        arr[i] = arr[i]/(len(points) * width)

    return arr












