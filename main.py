#Getting started with list
list1=["Tom","Tony",73,35]
print(len(list1))
print(list1)
print(list1[1])
print(list1[3])
print(list1[1:3])
for item in list1:
    print(item)
list2=[1,2,6,7]
list3=list1+list2
print(list3)
list4=[3,4,2]*3
print(list4)
list4.sort()
print(list4)