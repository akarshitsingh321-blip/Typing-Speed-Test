from time import *
import random as r
import mysql.connector as myc
from datetime import datetime

import tabulate as tab
mydb=myc.connect(host="localhost",user="root",password="mujhe_nahi_pata")
my_curser=mydb.cursor()
#my_curser.execute("create database users;")
my_curser.execute("use users_data")
#my_curser.execute("create table user_data(`S.No` int primary key auto_increment, Date varchar(15),Time varchar(20),Speed varchar(4),`Accuracy in %` varchar(4))")
simple="!!!!!!!!!!!!!!!!!!@@@$$$$$$$$$$$$ TYPING SPEED TEST $$$$$$$$$$$$@@@@@@@@@@@!!!!!!!!!!!!!!!!!!!!"
color="\033[37;46;3m"
yellow="\033[33;1;3m"
reset="\033[0m"
print(f"{color}{simple}{reset}")
style="""
 _____          ____               ____       _______   ______   _____   _______
   |    \   /  |    |  |  |\   |  |    \         |     /        /           |
   |     \/    |____|  |  | \  |  |   __         |     |____    \____       |
   |     |     |       |  |  \ |  |  |  |        |     |             \      |
   |     |     |       |  |   \|   \____/        |      \_____   ____/      |
"""
print(f"\033[96;1m {style} \033[0m")
print()
print(f"{color}{simple}{reset}")


def word(q):
    f=q.split()
    count=len(f)
    return count

def mistakes(a,b):
    Cyan = '\033[96;1m'
    Reset = '\033[0m'
    Red = '\033[91;1m'

    count = 0
    c = ""

    z = a.split()
    y = b.split()

    for i in range(len(y)):
        if i < len(z) and z[i] == y[i]:
            c += f"{Cyan}{y[i]}{Reset} "
        else:
            c += f"{Red}{y[i]}{Reset} "
            count += 1

    if len(z) > len(y):
        count += len(z) - len(y)

    return c,count


testinput=["Computer science with python is a major subject at senior secondary level of CBSE with an aim.",
           "This subject focuses on concepts of Computer Science and the basics of a programming languages Python",
           "This textbook has been so designed that it contains inclusive practical sessions at various points in the chapter."]
sample=r.choice(testinput)
print()
print()
print(f"\033[99;101;1;3m {sample} \033[0m")
t1=time()
user_input=input(f"{yellow}Enter The Text :{reset}")
list_of_user=user_input.split()
t2=time()
total=t2-t1
a=round(total)
minutes=a/60
words=word(user_input)
sp=words/minutes
mis=mistakes(sample,user_input)

speed=round(sp)
print(f"{yellow}Sample Sentence = ",sample)
print(f"{yellow}Your Mistakes    = {reset}",mis[0])
print(f"{yellow}Number of mistakes you done{reset} = ",mis[1])
print(f"{yellow}Your total taken time = {reset}",round(total),"seconds")
print(f"{yellow}Number of words :{reset}","words")
print(f"{yellow}Typing Speed = {reset}",speed,"words/minutes")
cor=len(list_of_user)-mis[1]
acc=cor/words
accuracy=round(acc*100)
print(f"{yellow}Accuracy{reset}",accuracy,"%")
now=datetime.now()
date=now.date()
time=now.time()


my_curser.execute("insert into user_data(Date,Time,Speed,`Accuracy in %`) values(%s,%s,%s,%s)",(date,time,speed,accuracy))
mydb.commit()
sql="select * from user_data order by `S.No` desc"
my_curser.execute(sql)
d=my_curser.fetchall()
data=[]
for i in d:
    data.append(i[1:])
header=["Date","Time","Speed","Accuracy"]
table=tab.tabulate(headers=header,tabular_data=data,tablefmt="heavy_grid")
print("DOU WANT YOU SEE YOUR PROGRESS?????")
conccesion=input("Write yes OR no = ")
if conccesion=="yes":
    print(f"\033[96;1m{table} \033[0m")
else:
    print("Thank You")