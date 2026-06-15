numberlist=[]
print("Enter 5 numbers")
num=int(input("1st number"))
numberlist.append(num)
num=int(input("2nd number"))
numberlist.append(num)
num=int(input("3rd number"))
numberlist.append(num)
num=int(input("4th number"))
numberlist.append(num)
num=int(input("5th number"))
numberlist.append(num)

print(numberlist)
choice=int(input("enter your choice \n 1.Sum\n 2.Average\n3.Maximum\n 4.Minimum "))
match choice:
    case 1:
        print("sum:",sum(numberlist))
    case 2:
        
        print("Average:" ,sum(numberlist)/len(numberlist))
    case 3:
        print("Max:", max(numberlist))
    case 3:
        print("Min:", min(numberlist))
    case _:
        print("Invalide")
        
