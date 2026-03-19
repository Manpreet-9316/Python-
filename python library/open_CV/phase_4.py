import cv2

#-> using web cam:
# cap = cv2.VideoCapture(0)

# while True:
#     ret, frame = cap.read() #ret = True/False , frame =image

#     if not ret:
#         print("Could not read the frame !")
#         break
#     else:
#         cv2.imshow("Webcam_Feed", frame)
#         if cv2.waitKey(1) & 0xFF == ord('q'): #& 0xFF = bitwise and opration, ord('q') = give ASCII value of q
#             print("quiting....")
#             break

# cap.release() #offf the webcam
# cv2.destroyAllWindows()





#-> To record and save the video :-
# camara = cv2.VideoCapture(0)

# frame_width = int(camara.get(cv2.CAP_PROP_FRAME_WIDTH))
# frame_height = int(camara.get(cv2.CAP_PROP_FRAME_HEIGHT))

# codec = cv2.VideoWriter_fourcc(*'XVID')  #compression format
# recorder = cv2.VideoWriter("my_video.mp4", codec, 20, (frame_width, frame_height))  # 20  = frame per second

# while True:
#     success, image = camara.read()
#     if not success:
#         break
#     else:
#         recorder.write(image)
#         cv2.imshow("recording_live", image)
#         if cv2.waitKey(1) & 0xFF == ord('q'): #& 0xFF = bitwise and opration, ord('q') = give ASCII value of q
#             print("quiting....")
#             break

# camara.release() #offf the webcam
# recorder.release()
# cv2.destroyAllWindows()

