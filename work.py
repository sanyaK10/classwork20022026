'''my_set = set()
my_set = set(["apple" , "banana" , "berry"])

my_set = {"apple" , "banana" , "berry","kiwi" }
my_set2 = {"mango", "kiwi","apple"}

fruits = ["apple" , "banana" , "berry"]

print("berry" in fruits)



froxen_fruits = frozenset(my_set | my_set2)
print(froxen_fruits)



sym_difference = my_set.symmetric_difference(my_set2)
sym_difference = my_set ^ my_set2
print(sym_difference)

my_set.symmetric_difference_update(my_set2)
print(my_set)


my_set.intersection_update(my_set2)
print(my_set)

difference = my_set.difference(my_set2)
difference = my_set - my_set2
print(difference)

my_set.difference_update(my_set2)
print(my_set)




intersect = my_set.intersection(my_set2)
intersect = my_set & my_set2
print(intersect)



union = my_set.union(my_set2)
union = my_set | my_set2
print(union)




print('apple' in my_set)
print("banana" not in my_set)

print(",".join(my_set))
my_set.add("banana")
print(",".join(my_set))
my_set.update(["mango",'kiwi'])
print(",".join(my_set))

my_set.remove("apple")
print(",".join(my_set))
my_set.discard("banana")
print(",".join(my_set))
my_set.pop()
print(",".join(my_set))
my_set.clear()
print(",".join(my_set))




# #print(my_set(0))

# print(my_set)
# print(type(my_set))

# print(len(my_set))
# counter =1
# new_set = {True,1,0,False}
# print(new_set)

# my_list = ["apple" , "banana" , "berry"]
# while counter < len(my_list):
#     print(my_list[counter])
#     counter+=1
# for item in my_list:
#     print(item)

# '''



# new_dictionary = dict()
# new_dictionary = {
#     "key" : "value",
#     10:12.3
# }

# print(new_dictionary)
# print(type(new_dictionary))

# contacts = {
#     "Aнтон" :"0500519843",
#     "Настя" : "0489875673"
#  }

# contacts_copy = contacts

# contacts_copy["Тарас"] = "782474828782473"
# print(contacts_copy["Тарас"])
# print(contacts["Aнтон"])
# contacts['Настя'] = "0489875673"
# print(contacts["Настя"])
# contacts['Кирило'] = "0489825673"
# print(contacts["Кирило"])

# contacts.update([("Катя", "098767373")])
# contacts.update(Катя= "098767373")
# print(contacts)
# contacts.pop("Антон")
# print(contacts)
# contacts.popitem()
# print(contacts)
# contacts.clear()
# print(contacts)

# for value in contacts.values:
#     print(value)

# for key in contacts.keys:
#     print(key)

# for key in contacts:
#     print(f"{key[0] } : {pair[1]


employees = {
    "Employee1"={
        "Name" :"Марія",
    "Position":"Manager",
    "Salary":39000
    },
    "Employee2"={
        "Name" :"Max",
    "Position":"Builder",
    "Salary":25000
    },
    "Employee1"={
        "Name" :"Sam",
    "Position":"Programist",
    "Salary":78000
    }
}
print(employees)














}
    