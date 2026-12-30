#Basic Operators 
#Concatenation of two strings
#Length of two strings
Str1='hello'
len1=len(Str1)

Str2='world'
len2=len(Str2)
final_str=Str1+Str2
print(final_str)
print("Length of Str1:", len1)
print("Length of Str2:", len2)


#Indexing
str3='Priyanshu_Jena'
print(str3[-5])

#Slicing
slice_str1=str3[:9]     #[0:9]
slice_str2=str3[9:]     #[9:len(str3)]
print(slice_str1)
print(slice_str2)

#String Functions 
str4='python is a programming language'
print(str4.endswith('language'))
print(str4.capitalize())
print(str4.replace('python','java'))
print(str4.find('programming'))
print(str4.count('a'))

#Practice 
person_name='Priyanshu$Jena'
print(person_name)
print(len(person_name))
print(person_name.find('$'))

#Conditional Statements
a=4
if (a>5):
    print("a is eligible to apply for the job")
elif (a==5):
    print("a is  eligible but with certasin criteria to apply for the job")
else:
    print("a is not eligible to apply for the job")

#Conditional statement questions practice 
Marks=92
if (Marks>=90):
    print("Grade A")
elif (Marks>=80):
    print("Grade B")
elif (Marks>=70):
    print("Grade C")
elif (Marks>=60):
    print("Grade D")
else:
    print("Grade F")

#Nested if else statements
age=95
if(age>=18):
    if(age>=80):
        print("You are not eligible to drive")
    else:
        print("You are eligible to drive")
else:
    print("You are not eligible to drive")


