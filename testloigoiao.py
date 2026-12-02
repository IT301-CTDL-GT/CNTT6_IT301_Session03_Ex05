calls = 0

def route_count(cells):
    global calls
    calls += 1
    if cells < 0:
        return 0
    if cells <= 1:
        return 1
    return route_count(cells - 1) + route_count(cells - 2)

for n in (10, 20, 25):
    calls = 0
    route_count(n)
    print(n, calls)