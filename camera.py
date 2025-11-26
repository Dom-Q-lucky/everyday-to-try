import cv2
#这里是先保持摄像头一直开启，并且向外传输图片的功能

class Camera:
    def __init__(self, desired_with = 1280, desired_height = 720, desired_fps = 30):
        self.desired_with = desired_with
        self.desired_height = desired_height
        self.desired_fps = desired_fps
        self.cap = None

    def on(self):
        cap = cv2.VideoCapture(0)
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.desired_with)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.desired_height)
        cap.set(cv2.CAP_PROP_FPS, self.desired_fps)
        self.cap = cap
        while True:
            ret, frame = self.cap.read()
            if not ret:
                print('无法获取正确的图像')
                break
            cv2.imshow('Camera', frame)
            if cv2.waitKey(1) & 0xff == ord('q'):
                break
        self.cap.release()   
        cv2.destroyAllWindows()

    def edit_img(self):
        ret, frame = self.cap.read()
        if not ret:
            print('failed to get the img')
            return None
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        

if __name__ == '__main__':
    cam = Camera()
    cam.on()
    while True:
        img = cam.edit_img()

# def open_camera_with_opencv():
#     # 1. 创建一个 VideoCapture 对象。参数 0 表示使用默认的摄像头。
#     # 如果你有多个摄像头，可以尝试 1, 2 等。
#     cap = cv2.VideoCapture(0)

#     # 检查摄像头是否成功打开
#     if not cap.isOpened():
#         print("错误：无法打开摄像头。")
#         return

#     print("摄像头已启动。按 'q' 键退出。")

#     # 2. 循环读取摄像头的每一帧
#     while True:
#         # ret: 一个布尔值，表示是否成功读取到帧
#         # frame: 捕获到的图像帧（NumPy 数组）
#         ret, frame = cap.read()
#         print( frame)
#         # 如果没有成功读取到帧，就退出循环
#         if not ret:
#             print("错误：无法读取视频流。")
#             break

#         # 3. 在一个窗口中显示帧
#         cv2.imshow('My Laptop Camera', frame)

#         # 4. 等待键盘输入。如果按下 'q' 键（ord('q') 返回 'q' 的 ASCII 码），则退出循环
#         if cv2.waitKey(1) & 0xFF == ord('q'):
#             break

#     # 5. 释放资源
#     cap.release()  # 释放摄像头
#     cv2.destroyAllWindows()  # 关闭所有 OpenCV 创建的窗口

# if __name__ == '__main__':
#     open_camera_with_opencv()