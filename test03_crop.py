import cv2
image=cv2.imread('opencv_logo.jpg')
crop=image[0:200,0:200]
cv2.imshow('crop',crop)
cv2.waitKey(0)