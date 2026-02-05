#Basic tuple

tuple=(2,4,6,8,10,12,14,16,18,20,20,20)
print(tuple)
print(type(tuple))

tuple2=(1,3,5,7,9,11,13,15,17,19)

tuple3=tuple+tuple2
print(tuple3)

print(tuple.count(20))
print(len(tuple))
print(len(tuple2))
print(tuple.index(20))
print(tuple2.index(19))

del tuple2
# print(tuple2)

t3=(10,20,30.30,"tuple",3+20j)
print(t3)