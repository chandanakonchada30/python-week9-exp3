import random
numbers=random.sample(range(1,101),20)
f=open("demo.txt","w+")
f.write(str(numbers))
print("numbers are generated!")
f.close()