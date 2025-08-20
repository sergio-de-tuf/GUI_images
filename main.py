#GUI for viewing images in Python

from tkinter import Tk, Label
from tkinter import PhotoImage
from glob import glob

def navigation_image(event):
    global present_img

    if event.keysym == "Right":
        if present_img < len(images) - 1:
            present_img += 1
    elif event.keysym == "Left":
        if present_img > 0:
            present_img -= 1

    label.config(image=images[present_img])  # Используем config для обновления

root = Tk()
root.title("Image Viewer")

present_img = 0

# Загрузка изображений (убедитесь, что папка images существует и содержит .png файлы)
images = [PhotoImage(file=image) for image in glob("images/*.png")]

# Проверка, что изображения загружены
if not images:
    print("No images found in images/*.png")
    exit()

label = Label(root, image=images[present_img])
label.pack()

root.bind("<Right>", navigation_image)
root.bind("<Left>", navigation_image)
root.mainloop()