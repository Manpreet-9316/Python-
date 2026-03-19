import cv2

image_1 =  cv2.imread(r"F:\programs\python-code\python library\open_CV\photo_2.png")
image = cv2.imread(r"F:\programs\python-code\python library\open_CV\output_1.png")
save_path = r"F:\programs\python-code\python library\open_CV\output.png"

#-> resize the image

# #->To show the image 
# if image is None:
#     print("Image is not Found !!")
# else:
#     resized = cv2.resize(image, (300, 500))
#     # cv2.imshow("Image_showing", image)
#     cv2.imshow("Rezied__showing", resized)
#     cv2.waitKey(0)
#     cv2.destroyAllWindows()
    
#     success = cv2.imwrite(save_path, resized)
#     if success:
#         print ("saved succesfuly")
#     else:
#         print("Could not saved !!")


#-> TO crop the image:
# if image is not None:
#     cropped = image[200:500, 150:400] 
# #to showe
#     cv2.imshow("Orignal_image", image)
#     cv2.imshow("Cropped_image", cropped)
#     cv2.waitKey(0)
#     cv2.destroyAllWindows()


#-> To rotate the image:
# if image is not None:
#     (h, w) = image.shape[:2]
#     center = (w//2, h//2)
#     M = cv2.getRotationMatrix2D(center, 60, 1.0)
#     rotated_img = cv2.warpAffine(image, M, (w, h))

#     cv2.imshow("orignal_imge", image)
#     cv2.imshow("Rotated_imge", rotated_img)

#     cv2.waitKey(0)
#     cv2.destroyAllWindows()

#-> To Flip the image:
# if image is not None:
#     flipped_horizontal = cv2.flip(image, 1)
#     flipped_vertical = cv2.flip(image, 0)
#     flipped_both = cv2.flip(image, -1)

#     cv2.imshow("orignal", image)
#     cv2.imshow("flipped_hori_img", flipped_horizontal)
#     cv2.imshow("flipped_veti_img", flipped_vertical)
#     cv2.imshow("flipped_both_img", flipped_both)
#     cv2.waitKey()
#     cv2.destroyAllWindows()

