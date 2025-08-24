from tkinter import *
import tkinter as tk
from geopy.geocoders import Nominatim
from tkinter import ttk,messagebox
from timezonefinder import TimezoneFinder
from datetime import datetime
import requests
import pytz

root=Tk()
root.title("KASHI CLIME CHECK")
root.geometry("900x500+300+200")
root.resizable(False,False)

def tellweather():
    try:
       city=textfield.get()
       geolocator= Nominatim(user_agent="geoapiExersices") # nominatim ek geolocation service hai (geopy library se). Yeh service city ke naam ko latitude aur longitude mein convert karti hai.
       location=geolocator.geocode(city) #geocode yaha geographical coordinates (latitude aur longitude) return karta hai. 
       obj=TimezoneFinder()
       result=obj.timezone_at(lng=location.longitude,lat=location.latitude)
       home=pytz.timezone(result)
       local_time=datetime.now(home)
       current_time=local_time.strftime("%I:%M %p")
       clock.config(text= current_time)
       name.config(text="CURRENT WEATHER")

     #weather
       api="https://api.openweathermap.org/data/2.5/weather?q="+city+"&appid=87180a1755916119b4e5f7179a957a4e"
       json_data=requests.get(api).json()
       condition=json_data['weather'][0]['main']
       description=json_data['weather'][0]['description']
       temp=int(json_data['main']['temp']-273.15)
       pressure=json_data['main']['pressure']
       humidity=json_data['main']['humidity']
       wind=json_data['wind']['speed']

       t.config(text=(temp,"°"))
       c.config(text=(condition,"|","FEELS","LIKE",temp,"°"))
       w.config(text=wind)
       h.config(text=humidity)
       p.config(text=pressure)
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")





#SEARCH BAR
search_bar=PhotoImage(file="copy of search.png")
image1=Label(image=search_bar)
image1.place(x=20,y=20)

textfield=tk.Entry(root,justify="center",width=20, font=("poppins",25,"bold"),bg="purple",border=0,fg="black")
textfield.place(x=50,y=40)
textfield.focus()

search_icon= PhotoImage(file="Copy of search_icon.png")
search_icon_image=Button(root,image=search_icon ,height= 40, borderwidth=0,cursor="hand2",bg="purple",command=tellweather)
search_icon_image.place(x=400,y=39)

#logo
logo_image=PhotoImage(file="copy of logo.png")
logo=Label(image=logo_image)
logo.place(x=150,y=100)

#bottom box
frame_image=PhotoImage(file="copy of box.png")
frame_myimage=Label(image=frame_image)
frame_myimage.pack(padx=5,pady=5,side=BOTTOM)

#label
label1=Label(root,text="WIND",font=("Helvetica",15,'bold'),fg="white",bg="#1ab5ef")
label1.place(x=120,y=400)

#TIME
name=Label(root, font=("arial",15,"bold"))
name.place(x=20,y=100)
clock=Label(root,font=("Helvetica",20))
clock.place(x=20,y=130)



label2=Label(root,text="HUMIDITY",font=("Helvetica",15,'bold'),fg="white",bg="#1ab5ef")
label2.place(x=250,y=400)

label3=Label(root,text="DESCRYPTION",font=("Helvetica",15,'bold'),fg="white",bg="#1ab5ef")
label3.place(x=430,y=400)

label4=Label(root,text="PRESSURE",font=("Helvetica",15,'bold'),fg="white",bg="#1ab5ef")
label4.place(x=650,y=400)

t=Label(font=("arial",70,"bold"),fg="#ee666d")
t.place(x=400,y=150)
c=Label(font=("arial",15,'bold'))
c.place(x=400,y=250)

w=Label(text="...",font=("arial",20,"bold"),bg="#1ab5ef")
w.place(x=120,y=430)

h=Label(text="...",font=("arial",20,"bold"),bg="#1ab5ef")
h.place(x=280,y=430)

d=Label(text="...",font=("arial",20,"bold"),bg="#1ab5ef")
d.place(x=450,y=430)

p=Label(text="...",font=("arial",20,"bold"),bg="#1ab5ef")
p.place(x=670,y=430)
root.mainloop()








