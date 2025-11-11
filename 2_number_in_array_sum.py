def twoNumberSum(array, targetSum):
    set_array = set(array)
    for num in array:
        target = targetSum - num
        if target in set_array and target is not num:
            return [num , target]
    return[]

