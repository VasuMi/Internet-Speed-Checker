from tkinter import *
import speedtest


def speedcheck():
    sp=speedtest.Speedtest()
    sp.get_servers()
    down=str(round(sp.download()/(10**6),3))+" Mbps"
    up=str(round(sp.upload()/(10**6),3))+" Mbps"
    lab_down.config(text=down)
    lab_up.config(text=up)

sp=Tk()
sp.title("Internet Speed Test")
sp.geometry("500x600")
sp.configure(bg="green")

lab=Label(
    sp,
    text="Internet Speed Test",
    font=("Segoe UI",30,"bold"),
    bg="orange")
lab.place(x=60,y=40, height= 50, width= 390)

lab=Label(
    sp,
    text="Download Speed Test",
    font=("Consolas",30,"bold"),
    bg="orange")
lab.place(x=60,y=130, height= 50, width= 390)

lab_down=Label(
    sp,
    text="00",
    font=("Consolas",30,"bold"),
    bg="orange")
lab_down.place(x=60,y=200, height= 50, width= 390)

lab=Label(
    sp,
    text="Upload Speed Test",
    font=("Consolas",30,"bold"),
    bg="orange")
lab.place(x=60,y=290, height= 50, width= 390)

lab_up=Label(
    sp,
    text="00",
    font=("Consolas",30,"bold"),
    bg="orange")
lab_up.place(x=60,y=360, height= 50, width= 390)

button= Button(
    sp, 
    text="Check Speed",
    font=("Arial",20,"bold"),
    relief=RAISED,
    bg="red",
    command=speedcheck)
button.place(x=60,y=460, height= 50, width= 390)

sp.mainloop()