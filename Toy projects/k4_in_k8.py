relations = []

big_k = 8

reds = [2, 3, 5, 6]

greens = []
for i in range(1, big_k):
    if not (i in reds):
        greens.append(i)


# print(reds)
# print(greens)


for i in range(big_k):
    for red in reds:
        edge = (i, (i+red)%big_k, "r")

        relations.append(edge)
        
# relations_with_zero = []
# for relation in relations:
#     if 0 in relation:
#         relations_with_zero.append(relation)

# # print(relations_with_zero)

# linked_with_zero = []
# for rel in relations_with_zero:
#     for i in range(1, big_k):
#         if i in rel and not i in linked_with_zero:
#             linked_with_zero.append(i)

# print(linked_with_zero)


for rel in relations:
    for i in range(len(reds)):
        current_num = reds[i]

        next_num = reds[(i+1) % len(reds)]
        if current_num in rel: 
            # print(str(current_num) + "**** " + str(rel))
            if  next_num in rel:
                print(str(current_num) + str(next_num) + " *IN*  " + str(rel))

            

        