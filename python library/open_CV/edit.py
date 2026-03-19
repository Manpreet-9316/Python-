import cv2

image = cv2.imread(r"F:\programs\python-code\python library\open_CV\output_1.png") # img_hight = 500, width = 300

#->To show the image 
def show_img(name, output):
    cv2.imshow(name, output)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

#-> To show blur effect:
blurred = cv2.GaussianBlur(image, (9, 9), 6)
# show_img("image", image)
show_img("blur image", blurred)