import random
import time

def min_max_one_pass(lst):
    lo=hi=lst[0]
    for x in lst:
        if x<lo:
            lo=x
        if x>hi:
            hi=x
    return lo,hi

def min_max_builtin(lst):
    return min(lst),max(lst)

lst=[5,2,8,1,9,3]
print('список:',lst)
print("n=",len(lst))
print("один проход", min_max_one_pass(lst))
print("min+max", min_max_builtin(lst))

big=[random.randint(-10**9,10**9) for _ in range(10**6)]

t=time.perf_counter()
r1=min_max_one_pass(big)
t1=time.perf_counter()-t

t=time.perf_counter()
r2=min_max_one_pass(big)
t2=time.perf_counter()-t
print("\nn=",len(big))
print("один проход:", r1,f"{t1:.3f} c")
print("min+max:  ", r2,f"{t1:.3f} c")
print("результаты совпаадают:", r1==r2)
