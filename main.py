
import math
import sys

print("==================\nArea Calculator 📐\n==================")

print("1) Triangle\n2) Rectangle\n3) Square\n4) Circle\n5) Quit")

answer = int(input("Which shape:"))

if answer == 1:
    trianglebase = int(input("Base:"))
    triangleheight = int(input("Height:"))
    trianglearea = ((trianglebase * triangleheight)/2)
    print("The area is" , trianglearea)
  

elif answer == 2:
    rectanglebase = int(input("Base:"))
    rectangleheight = int(input("Height:"))
    rectanglearea = (rectanglebase * rectangleheight)
    print("The area is" , rectanglearea)

elif answer == 3:
    squareside = int(input("Sidelength:"))
    squarearea = (squareside**2)
    print("The area is" , squarearea)

elif answer == 4:
    circleradius = int(input("Radius:"))
    circlearea = (math.pi * circleradius**2)
    print("The area is" , circlearea)


elif answer == 5:
    sys.exit()

else:
     print("Invalid! Please try again!")

  


