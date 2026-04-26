import cv2
gray=cv2.imread('opencv_logo.jpg',cv2.IMREAD_GRAYSCALE)
laplacian=cv2.Laplacian(gray,cv2.CV_64F)#cv2.CV_64F 的意义：输出用 64 位浮点数保存，避免二阶导数产生负值或超过 0~255 时被截断/溢出。
canny=cv2.Canny(gray,100,200)
cv2.imshow('gray',gray)
cv2.imshow('laplacian',laplacian)
cv2.imshow('canny',canny)
cv2.waitKey(0)