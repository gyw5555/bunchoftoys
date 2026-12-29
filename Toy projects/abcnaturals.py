from itertools import combinations
import math


p,q,r = 7, 11, 13

a, b, c = p*q, p*r, q*r
k = 6
centre = p*q*r*k
radius = int((c-1)/2)

block = [i for i in range(centre-radius, centre+radius+1)]
# print(block)

three_subsets = list(combinations(block, 3))
# print(three_subsets)

abc = a*b*c

for subset in three_subsets:
    product = math.prod(subset)
    if product % abc == 0:
        print("===============================================================================================")
        print(subset)
    # else:
        # print("yep")
    
    





    