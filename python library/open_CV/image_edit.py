import cv2

# image = cv2.imread(r"F:\programs\python-code\python library\open_CV\output_1.png") # img_hight = 500, width = 300


# ->To save the image
def save(name , save_path):
    s = cv2.imwrite(name, save_path)
    if s:
        print("Iamge saved succesfuly !!")
    else:
        print("Sory, i can't save your image")


#->To show the image 
def show_img(name, output):
    cv2.imshow(name, output)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


# -> To draw the line on image :
def draw_line(image):
    pt1 = int(input("Enter firt point i.e.(x,y) : "))
    pt2 = int(input("Enter second point i.e.(x,y) : "))
    color = (0, 255, 0)
    thikness = int(input("Enter the thikness of line : "))
    line = cv2.line(image, pt1, pt2, color, thikness)
    show_img("line_drawing", line)


# -> To draw the rectangle on image :
def draw_rectangle(image):  # pt1 = up left corner,  pt2 = down right corner
    pt1 = int(input("Enter top left corner point i.e.(x,y) : "))
    pt2 = int(input("Enter down right corner point i.e.(x,y) : "))
    color = (0, 255, 0)
    thikness = int(input("Enter the thikness of line : "))
    rectangle = cv2.rectangle(image, pt1, pt2, color, thikness)
    show_img("rectangle_drawing", rectangle)


# -> To draw the circle on image :
def draw_circle(image):
    center = int(input("Enter the center of circle i.e. (x,y) : ")) # center point
    radius = int(input("Radius of circle : "))
    color = (11, 175, 117)
    thikness = int(input("Enter the thikness of line : "))
    circle = cv2.circle(image)
    show_img("circle_drawing", circle)


# -> To add text on image :
def add_text(image):
    text = ("Enter the text : ")
    org = int(input("Enter the point i.e.(x,y) : "))
    font = cv2.FONT_HERSHEY_SCRIPT_COMPLEX
    font_scale = 1.0
    color = (138, 0, 196)
    thikness = int(input("Enter the thikness of line : "))
    text = cv2.putText(image, text, org, font, font_scale,  color, thikness)
    show_img("add_text", text)

# main function:
image = input("Enter the path of image : ")

if image is None:
    print("Image cant load !!")
else:
    print("OPTION :-\n1. Draw line\n2. Draw rectangle\n3. Draw circle\n4. Add Text")
    option = int(input("Enter your choice : "))
    match option:
        case 1: 
            draw_line(image)
        case 2:
            draw_rectangle(image)
        case 3:
            draw_circle(image)
        case 4:
            add_text(image)
        case _:
            print("Invaild choice !")

