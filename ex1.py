

try:

    a=int(input("enter the data1"))
    b=int(input("enter the data2"))

    c=a//b

    print(c)
except ZeroDivisionError as err:
    print("theZeroDivisionError is : ", err)


except ValueError as err:
    print("the ValueError is : ", err)

except TypeError as err:
    print("the TypeError is : "+ err)

else:
    print("when there is no err i will execute................")

finally:
    print("i will always execute")
print("see u again")