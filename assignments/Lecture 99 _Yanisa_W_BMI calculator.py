from tkinter import *

def leftClickButton(event):
    BMI = float(textBoxweight.get())/(float(textBoxHeight.get())/100)**2
    print(BMI)
    labelResult.configure(text=f"ค่า BMI คือ {BMI:.2f}")

    if BMI >= 30.0:
        result = "อ้วนมาก"
    elif BMI >= 25.0:
        result = "อ้วน"
    elif BMI >= 23.0:
        result = "น้ำหนักเกิน"
    elif BMI >= 18.6:
        result = "น้ำหนักปกติ เหมาะสม"
    else:
        result = "ผอมเกินไป"

    labelBMI.configure(text=f"คุณอยู่ในเกณฑ์ {result}")

MainWindow = Tk()

labelHeight = Label(MainWindow,text = "ส่วนสูง (ซม.)")
labelHeight.grid(row=0,column=0)
textBoxHeight = Entry(MainWindow)
textBoxHeight.grid(row=0,column=1)


labelweight = Label(MainWindow,text = "น้ำหนัก (กก.)")
labelweight.grid(row=1,column=0)
textBoxweight = Entry(MainWindow)
textBoxweight.grid(row=1,column=1)

calculateButton = Button(MainWindow,text = "คำนวณ")
calculateButton.bind("<Button-1>",leftClickButton)
calculateButton.bind("<Button-1>",leftClickButton)
calculateButton.grid(row=2,column=1)

labelResult = Label(MainWindow,text = "")
labelResult.grid(row=3,column=0, columnspan=2, sticky=W)

labelBMI = Label(MainWindow,text = "")
labelBMI.grid(row=4,column=0, columnspan=2, sticky=W)

MainWindow.mainloop()

