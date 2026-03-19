import cv2

image = cv2.imread("F:\programs\python-code\python library\open_CV\photo.webp")

# --> To check image is loaded or not :-
# if image is None:
#     print("Image is not found!")
# else:


#--> To Display The image :-
# if image is not None:
#     cv2.imshow("Image_showing", image) # To open the window
#     cv2.waitKey(0) #Wait for key
#     cv2.destroyAllWindows() # Close the window
# else:
#     print("Image is not found!")


# #--> To save the Image :-
# if image is not None:
#     save_path = ("F:\programs\python-code\python library\open_CV\output.png")
#     success = cv2.imwrite(save_path, image)
#     if success:
#         print("Image saved succesfully !!")
#     else:
#         print("Image is could not saved !")
# else:
#     print("Image is could not load !")


#--> to show the dimmensions of image :-
if image is not None:
    h, w, c = image.shape
    print(f"Image Loaded:-\nHeight : {h}\nWidth : {w}\nChennal : {c}")
else:
    print("Could not load image !")


#--> To convert colur image to black/white image
# if image is not None:
#     gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
#     cv2.imshow("Grayscale_img", gray)
#     cv2.waitKey(0)
#     cv2.destroyAllWindows()
# else:
#     print("Image could not loaded !!")

