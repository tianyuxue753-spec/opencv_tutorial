import cv2
image=cv2.imread('opencv_logo.jpg')#读取彩色图片。imread 默认是 BGR 顺序的 3 通道图像，所以 image 的形状一般是 (高, 宽, 3)。
cv2.imshow('blue',image[:,:,0])#显示蓝色通道。image[:,:,0] 是 numpy 数组切片，表示取所有行和所有列的第 0 个通道（蓝色通道）。
cv2.imshow('green',image[:,:,1])#显示绿色通道。image[:,:,1] 是 numpy 数组切片，表示取所有行和所有列的第 1 个通道（绿色通道）。
cv2.imshow('red',image[:,:,2])#显示红色通道。image[:,:,2] 是 numpy 数组切片，表示取所有行和所有列的第 2 个通道（红色通道）。
gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)#将彩色图像转换为灰度图像。cvtColor 是色彩空间转换函数，cv2.COLOR_BGR2GRAY 表示从 BGR 转换为灰度。
cv2.imshow('gray',gray)#显示灰度图像。
cv2.waitKey(0)#作用： 等待用户按键事件。 cv2.waitKey(delay)
#delay：等待时间（毫秒），0 表示无限等待，其他值表示等待指定时间
#重要点：如果 delay 为 0，会等待用户按键；如果 delay 为正数，会等待指定时间；如果 delay 为负数，会立即返回。
cv2.destroyAllWindows()#作用：销毁所有窗口。