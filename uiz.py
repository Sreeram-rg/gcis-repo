def even(num):
    if num%2==0:
        print('even')
    else:
        print("odd")
def pos(num):
    if num>=0:
        print('positive')
    else:
        print('negative')
def square(num):
    sqr = num**2
    print(sqr)
def cube(num):
    cub=num**3
    print(cub)

def main():
    num = int(input("enter number ->"))
    even(num)
    pos(num)
    square(num)
    cube(num)
main()
