#input and output

#for print 
# print("helow this is me dev ",end="\n")
# print("dev" , "is" , "on the" , "way" , sep="_")

# names = [ 'dev' , 'arnab' , 'amit' ]

# for x in names:
#     print(x , end = "_")

    # now for input
# age = input("enter your age =") 
# print(age)


name,country = input("enter your name and country =").split("/")
print(name , country)

# string concatination

print("my name is ="+name+" ,  i am from ="+country)

#formating

print(f"my name is={name},i am from={country}")
print("my name is {}, i am from {}".format(name,country))

