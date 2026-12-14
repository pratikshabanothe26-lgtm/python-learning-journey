#project 2= student marks calculator

english=int(input("enter the marks of english subject:"))
math=int(input("enter the marks of math:"))
data_structure=int(input("enter the marks of data structure:"))
toc=int(input("enter the marks of toc:"))
java=int(input("enter the marks of java:"))

total_subject=english+math+data_structure+toc+java
percentage=total_subject/500*100

print("total marks:",total_subject)
print("percentage:",percentage)
