my_set = {1,2,2,3,4,4,4,5}
print("Set: ", my_set)

my_set.add(7)
print("Updated Set: ", my_set)

set1 = my_set
set2 = {2,4,4,6}

print("\nSet 1 ", set1)
print("Set 2 ", set2)
print("Difference")
print(set1.difference(set2))
print("Symmetric Difference")
print(set1.symmetric_difference(set2))
print("Unions")
print(set1.union(set2))
print(set2.union(set1))
print("Intersections")
print(set1.intersection(set2))
print(set2.intersection(set1))