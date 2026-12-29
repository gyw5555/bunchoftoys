from itertools import permutations

colours = ['r', 'b', 'g']
heads = [2, 3, 4, 5]
fnargs = []

for colour in colours:
    for head in heads:
        fnargs.append([colour, head])

print("AAAAAAAAAAAAAAAAAAAAAAAAA")

all_perms = list(permutations(fnargs))
# all_perms = []

good_perms= []
i = 0

for perm in all_perms:
    # print(i + "of" + len(all_perms))
    is_good_perm = True
    for i in range(len(perm) - 1):
        current_fnarg = perm[i]
        next_fnarg = perm[i+1]
        if current_fnarg[0] == next_fnarg[0]:
            is_good_perm = False
            break
        if current_fnarg[1] == next_fnarg[1]:
            is_good_perm = False
            break
    if is_good_perm:
        good_perms.append(perm)

        
print(len(good_perms))














        
