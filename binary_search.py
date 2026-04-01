
#binary search is always faster
#in my own terms binary search is taking an entire sorted list and then it cut the list in half 
#if the target is greater than the middle element it has to be on the right side so we iterate only the right side
# and the left side is to be discarded and vice a versa 
#it repeats till it find the target 

#naive search
def naive_search(l, target):
    for i in range (len(l)):
        if l[i] == target:
            return i
    return -1

# binary search
def binary_search(l, target, low =None, high=None):
    if low is None :
        low = 0 
    if high is None:
        high = len(l) -1

    if high < low :
        return -1

    mid_point = (low+high) // 2

    if l[mid_point] == target :
        return mid_point
    elif target < l[mid_point] :
        return binary_search(l, target, low, mid_point -1)
    else :
        #target > l[mid_point]
        return binary_search(l, target,mid_point + 1, high)
    
if __name__ == '__main__':
    l = [1,3,5,10,12]
    target = 10 
    print(naive_search(l, target))
    print(binary_search(l, target))