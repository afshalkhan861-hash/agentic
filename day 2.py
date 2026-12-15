# # a = 0
# # while a<10:
# #     print(a, end=',')
# #     a += 1
# # def add (n):
# #     print(n**3)
# # add(5)

# def square_cube(lst):
#     for n in lst:
#         if n%2 == 0 :
#             print(f"{n} {n**2}")
#         else:
#             print(f"{n}{n**3}")

# lst = [1,2,3,4,5,6,7,8,9]
# square_cube(lst)
# def square (n):
#     sq = n**2
# #     return sq

# print(square(10))
def make_profile(name,age,city,qualification,subject):
    profile = {'name':name,'age':age,'city':city,'qualification':qualification,'subject':subject}
    return profile
name = input("enter name :")        
age = input("enter age: ")
city = input("enter city: ")      
qualification = input("enter qualification: ")  
subject = input("enter subject : ")
make_profile(name,age,city,qualification,subject)
def make_profile(name,age,city,qualification,subject,*other_info):           
    profile = {'name':name,'age':age,'city':city,'qualification':qualification,'subject':subject, 'other_info':other_info}
    return profile
make_profile('usman', 20 , 'karachi' , 'graduate' , 'AI' , 'male' , 'love to have biryani' , 'playing game')
profiles = []                                                                                           

while True:
    name  = input("enter your name : or press q to quit")    

    if name =='q':

        break

    name = input("enter name :")

    age = input("enter age: ")

    city = input("enter city: ")

    qualification = input("enter qualification: ")

    subject = input("enter subject : ")

    other_info = input("enter your other details")

    profiles.append(make_profile(name,age,city,qualification,subject,other_info))

print("list of profiles: ")

print(profiles)