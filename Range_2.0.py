def my_own_range(start, final = None, step = 1):
    if final == None:
        final = start
        start = 0
    if step > 0:
        while start < final:
            yield start
            start += step
    else:
        while start > final:
            yield start
            start += step
for i in my_own_range(11, None, 5): #can be implemetned input for start, final, step
    print(i, end = ' ')