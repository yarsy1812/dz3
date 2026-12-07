def count_routes(n, blocked):
    if n<0:
        return 0
    elif n in blocked:
        return 0
    elif n==0:
        return 1
    step1=count_routes(n - 1, blocked)
    step2=count_routes(n - 2, blocked)
    step3=count_routes(n - 3, blocked)
    return step1+step2+step3
print(count_routes(3, []))
print(count_routes(4, [2]))
print(count_routes(3, [1, 2]))
print(count_routes(0, []))