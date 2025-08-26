import tkinter
import tkinter.ttk
from PIL import Image, ImageTk




def get_BMI():
    height_in_meter = float(height_var.get()) / 100
    weight_in_kg = float(weight_var.get())
    bmi_value = round(weight_in_kg / height_in_meter**2, 1)
    print(bmi_value)
    
def get_current_height():
    return f'{current_height_value.get():.1f}'   


def slider_heigth_changed(value):
    current_weight = int(float(get_current_weight()))
    current_height = int(float(get_current_height()))
    height_var.set(current_height)
    img_person = Image.open('bin/man.png')
    img_person_resized = img_person.resize([10 + current_weight, 10 + current_height])
    man_image = ImageTk.PhotoImage(img_person_resized)
    second_image.config(image=man_image)
    second_image.place(x=70 - current_weight*0.1, y=550 - current_height)
    second_image.image = man_image
    tkinter.Label(master=window, image=scale, bg='lightblue').place(x=20, y=310)

def get_current_weight():
    return f'{current_weight_value.get():.1f}'   


def slider_weight_changed(value):
    current_weight = int(float(get_current_weight()))
    current_height = int(float(get_current_height()))
    weight_var.set(current_weight)
    img_person = Image.open('bin/man.png')
    img_person_resized = img_person.resize([10 + current_weight, 10 + current_height])
    man_image = ImageTk.PhotoImage(img_person_resized)
    second_image.config(image=man_image)
    second_image.place(x=70 - current_weight*0.1, y=550 - current_height)
    second_image.image = man_image
    tkinter.Label(master=window, image=scale, bg='lightblue').place(x=20, y=310)


window = tkinter.Tk()
window.title('BMI Calculator')
window.geometry('470x580+300+200')
window.resizable(False, False)
window.config(bg='#f0f1f5')

#icon
image_icon = tkinter.PhotoImage(file='bin/icon.png')
window.iconphoto(False, image_icon)


#top
top_image_obj = tkinter.PhotoImage(file='bin/top.png')
top_image = tkinter.Label(master=window, image=top_image_obj, bg='#f0f1f5')
top_image.place(x=-10, y=-10)

#bottom
bottom_bg = tkinter.Label(
    master=window,
    width=72,
    height=18,
    bg='lightblue')
bottom_bg.pack(side=tkinter.BOTTOM)

# 2 boxes
box = tkinter.PhotoImage(file='bin/box.png')
tkinter.Label(master=window, image=box).place(x=20, y=100)
tkinter.Label(master=window, image=box).place(x=240, y=100)


# scale
scale = tkinter.PhotoImage(file='bin/scale.png')
tkinter.Label(master=window, image=scale, bg='lightblue').place(x=20, y=310)

## Slider 1
current_height_value = tkinter.DoubleVar()

style = tkinter.ttk.Style()
style.configure('TScale', background='white')
slider = tkinter.ttk.Scale(
    master=window,
    from_=0, to=220,
    orient='horizontal',
    style='TScale',
    command=slider_heigth_changed,
    variable=current_height_value
)
slider.place(x=80, y=250)

## Slider 2
current_weight_value = tkinter.DoubleVar()

slider = tkinter.ttk.Scale(
    master=window,
    from_=0, to=220,
    orient='horizontal',
    style='TScale',
    command=slider_weight_changed,
    variable=current_weight_value
)
slider.place(x=300, y=250)

# Entry box
height_var = tkinter.StringVar()
height_var.set(get_current_height())
height_entry = tkinter.Entry(
    master=window,
    textvariable=height_var,
    width=5,
    font=('arial', 50),
    bg='#fff',
    fg='#000',
    bd=0,
    justify=tkinter.CENTER
)
height_entry.place(x=35, y=160)

weight_var = tkinter.StringVar()
weight_var.set(get_current_weight())
weight_entry = tkinter.Entry(
    master=window,
    textvariable=weight_var,
    width=5,
    font=('arial', 50),
    bg='#fff',
    fg='#000',
    bd=0,
    justify=tkinter.CENTER
)
weight_entry.place(x=255, y=160)

# man image
second_image = tkinter.Label(master=window, bg='lightblue')
second_image.place(x=70, y=530)


# Result Button

button_result = tkinter.Button(
    master=window, text='View Report', width=15, height=2,
    font=('arial', 10, 'bold'), bg='#1f6e68', fg='white',
    command=get_BMI
)
button_result.place(x=280, y=340)



window.mainloop()
