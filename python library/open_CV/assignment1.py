import cv2

print("Enter your image address :- ")
image_path = input()

#To read the image:
image = cv2.imread(image_path)


def show(image):
    cv2.imshow("Image_showing", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def black_White(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    cv2.imshow("Gray_image_showing", gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def save ():
    save_path = input("Enter the save path of file :- ")
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    success = cv2.imwrite(save_path, gray)
    if success:
        print("File saved successfuly !!")
    else:
         print("File could not save !!")

#To check :
if image is None:
    print("Image is not Found !!")
else :
    print("Image is loaded succesfully !!")
    print("Option :\n1. Showe_image\n2. Convert into B/W\n3. save imge\n")

    option = (int(input("Enter your choice : ")))
    match option:
        case 1:
            show(image)
        case 2:
            black_White(image)
        case 3:
            save ()
        case _:
            print("Invaild choice !")
    



