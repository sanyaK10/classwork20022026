import random
set1 = set(random.randint(1, 20) for i in range(10))
set2 = set(random.randint(1, 20) for i in range(10))
print("множина 1 ", set1)
print("множина 2 ", set2)
print("спільні елементи ", set1 & set2)
print("різниця ", set1 - set2)
print("об'єднання ", set1 | set2)
