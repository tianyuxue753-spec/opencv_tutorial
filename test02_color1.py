import cv2
image=cv2.imread('opencv_logo.jpg')
cv2.imshow('blue',image[:,:,0])
cv2.imshow('green',image[:,:,1])
cv2.imshow('red',image[:,:,2])
cv2.waitKey(0)
cv2.destroyAllWindows()