num=int(input("enter the number"))
temp=num
sum=0

while temp>0:
    digit=temp%10
    sum=sum+digit**3
    temp=temp//10

    if sum==num:
        print("its amstrong number")
    else:
        print("its not a amstrong number")
