'''#CODE1
x=int(input('enter a number'))
if x>50:
    print(2*(x-50))
else:
    if x<20:
        print(50-x)
    else:
        print(2*(50-x))
'''
#CODE2
"""
ss=int(input('enter the scheduled sessions:'))
ats=int(input('enter the attended sessions:'))
op=int(input('enter 1 for outstanding payment and 0 for no dues:'))
m=int(input('enter the months as a member:'))
if ats/ss*100>=80.00 and op==0 and m>=6:
    print('Congratulations! You qualify for the speacial discount on membership renewal')
elif ats//ss*100<80:
    print('Sorry, you do not qualify for the special discount on membership renewal(Attendance<80%')
elif op!=0:
    print('Sorry, you do not qualify for the special discount on membership renewal(Outstanding payment')
elif m<6:
    print('Sorry, you do not qualify for the special discount on membership renewal(Not a member for atleast 6 months')

"""
#CODE22
'''
x=int(input())
while x>0:
    if x>=1000:
        x=x-1000
        print('M')
    elif x>500:
        x = x - 500
        print('D')

    elif x>=100:
        x = x - 100
        print('C')

    elif x>=50:
        x = x - 50
        print('L')

    elif x>=10:
        x = x - 10
        print('X')

    elif x>=5:
        x = x - 5
        print('V')

    elif x>=1:
        x = x - 1
        print('I')
'''

#CODE21
'''x=int(input('enter a number'))
l=[]
for x in range(x):
    y=int(input('enter a number'))
    l.append(y)
l.sort()
print(l[-2])'''

#CODE20
x=int(input())
status=True
for i in range(2,x):
    for j in range(2,i):
        if i%j==0:
            status=False
            break
        else:
            status=True
    if status:
        if x%i==0:
            print(i)
