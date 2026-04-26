import cv2
print(cv2.__version__)
image=cv2.imread('opencv_logo.jpg',cv2.IMREAD_COLOR)#作用：从硬盘读取一张图片文件，变成 OpenCV 可处理的图像数据（本质是一个 numpy.ndarray）。
#常用形式：img = cv2.imread(filename, flags)
#flags：读取方式
#cv2.IMREAD_COLOR（默认）：彩色读入（BGR 三通道）
#cv2.IMREAD_GRAYSCALE：灰度读入（单通道）
#cv2.IMREAD_UNCHANGED：按原样读入（包括 alpha 通道等）
#重要点：如果路径不对或读失败，返回 None
print(image.shape)
cv2.imshow('opencv_logo',image)#作用：把图像显示在一个窗口里。
#常用形式：cv2.imshow(window_name, image)
#window_name：窗口名称（字符串）
#image：要显示的图像（numpy.ndarray）
#重要点：如果窗口不存在，会自动创建；如果窗口已存在，会显示新图像覆盖旧图像。
cv2.waitKey(0)#作用：等待用户按键事件。
#常用形式：cv2.waitKey(delay)
#delay：等待时间（毫秒），0 表示无限等待，其他值表示等待指定时间
#重要点：如果 delay 为 0，会等待用户按键；如果 delay 为正数，会等待指定时间；如果 delay 为负数，会立即返回。
cv2.destroyAllWindows()#作用：销毁所有窗口。
#常用形式：cv2.destroyAllWindows()
#重要点：如果窗口存在，会销毁窗口；如果窗口不存在，会不执行任何操作。