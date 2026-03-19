import cv2

image = cv2.imread(r"F:\programs\python-code\python library\open_CV\output_1.png") # img_hight = 500, width = 300

#->To show the image 
def show_img(name, output):
    cv2.imshow(name, output)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


#-> To draw the line on image :
# pt1 = (50,0)
# pt2 = (50, 490)
# color = (0, 255, 0)
# thikness = 4
# line = cv2.line(image, pt1, pt2, color, thikness)
# show_img("line_drawing", line)


#-> To draw the rectangle on image :
# pt1 = (50,50) # up left corner
# pt2 = (250, 250) # down right corner
# color = (0, 255, 17)
# thikness = 2
# rectangle = cv2.rectangle(image, pt1, pt2, color, thikness)
# show_img("rectangle_drawing", rectangle)


#-> To draw the circle on image :
# center = (150,150) # center point
# radius = 100
# color = (11, 175, 117)
# thikness = 2
# circle = cv2.circle(image, center, radius, color, thikness)
# show_img("circle_drawing", circle)


#-> To add text on image :
# (text = "width: 300"
# org = (140, 490)
# font = cv2.FONT_HERSHEY_SCRIPT_COMPLEX
# font_scale = 1.0
# color = (138, 0, 196)
# thikness = 2)
# text = cv2.putText(image, text, org, font, font_scale,  color, thikness)
# show_img("add_text", text)


