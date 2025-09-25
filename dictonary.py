# info={
#     "name":"sachin singh",
#     "cgpa":6,
#     "learning":"dictonary",
#     "marks":[10,23,45]
# }
# print(info)
# print(type(info))
# #to fetch the values of key from dictonary
# print(info["name"])
# print(info["marks"])
# # assign new value to the key
# info["name"]="rajat singh"
# print(info)
# # in this we take new [key:value] pair
# info["surname"]="chandel"
# print(info )
# print(len(info))
# #methods in dictonary

# print(info.keys())
# print(info.values())
# print(info.items())
# print(info.get("name"))
# info.update({"city":"kanpur"})
# print(info)



# #Nested dictionary
# student={
#     "name":"rajiv",
#     "marks":{
#         "phy":60,
#         "chem":80,
#         "maths":90

#     }
# }

# print(student)
# print(student["marks"])
# print(student["marks"]["chem"])



# dict={
#     "table":("a piece of furniture","list of fact and figure"),
#     "cat":"a small animal"
# }
# print(dict)
# print(len(dict))
# dict["dog"]=" is pet animal"  # we also use dict.update(["dog":"is pet animal"])
# print(dict)
# print(dict.keys())
# print(dict.values())

subject={}
sub_1=int(input("enter phy:"))
sub_2=int(input("enter chem:"))
sub_3=int(input("enter maths:"))
subject.update({"phy":sub_1})
subject.update({"chem":sub_2})
subject.update({"maths":sub_3})
print(subject)