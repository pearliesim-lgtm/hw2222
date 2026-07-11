items=["A","B","C"]
n=len(items)
for mask in range(2**n):
    subset=[]
    for i in range(n):
        if(mask>>i)&1==1:
            subset.append(items[i])
    
    print(f"Mask{mask}:{subset}")

print("\n--Bit Difference---")
num1=5
num2=3

diff=bin(num1+num2).count("1")
print(f"Difference between 5 and 3 is:{diff}bits")
