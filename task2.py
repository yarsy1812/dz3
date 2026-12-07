def count_numbers(data):
    if data==[]:
        return 0
    first=data[0]
    rest=data[1:]
    if type(first)==list:
        count_first=count_numbers(first)
    else:
        count_first=1
    return count_first+count_numbers(rest)
print(count_numbers([2, [5, 7], [], [9, [1, 3]]]))
print(count_numbers([]))
print(count_numbers([[], [[]]]))
print(count_numbers([1, [2, [3]], 4]))