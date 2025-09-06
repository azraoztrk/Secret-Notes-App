from tkinter import *
import os
from PIL import ImageTk, Image
import pybase64
from tkinter import messagebox

window = Tk()
window.title("Secret Notes")
window.config(bg="white")
window.minsize(300, 600)

label = Label(text="Enter your title", bg="white", fg="black")
label.place(x=100, y=140)

entry=Entry(width=20)
entry.place(x=50, y=170)
entry.focus()

label_2=Label(text="Enter your secret", bg="white", fg="black")
label_2.place(x=90, y=200)

text=Text(width=30, height=15)
text.place(x=37, y=225)

label_3=Label(text="Enter master key", bg="white", fg="black")
label_3.place(x=90, y=440)

entry_2=Entry(width=20)
entry_2.place(x=50, y=465)

save_folder = os.path.expanduser("/Users/azraozturk/PycharmProjects/SecretNotesApp")
os.makedirs(save_folder, exist_ok=True)


def save_as_text_file():
    try:
        kaydedilecek_text = entry.get()
        kaydedilecek2_text = text.get('1.0', END)

        if not kaydedilecek_text:
            label.config(text="Başlık boş olamaz!")
            return

        save_folder = os.path.expanduser("/Users/azraozturk/PycharmProjects/SecretNotesApp")
        os.makedirs(save_folder, exist_ok=True)
        filename = kaydedilecek_text.strip().replace(" ", "_") + ".txt"
        file_path = os.path.join(save_folder, filename)

        with open(file_path, 'w') as file:
            file.write(f"{kaydedilecek_text}\n{kaydedilecek2_text}")

        entry.delete(0, END)
        entry_2.delete(0, END)
        text.delete('1.0', END)

    except Exception as e:
        label.config(text=f"Error: {str(e)}")

def encrypt():
    password = entry_2.get().strip()
    secret=text.get(1.0, END).strip()

    if not password:
        messagebox.showwarning("Warning", "Incorrect password!")
        return

    text.delete('1.0', END)
    combined=f"{password}:{secret}"
    encoded=pybase64.b64encode(combined.encode("utf-8")).decode("utf-8")
    text.insert(END, encoded)

def decrypt():
    password = entry_2.get().strip()
    secret = text.get(1.0, END).strip()

    if not password:
        messagebox.showwarning("Warning", "Please enter a password!")
        return

    try:
        decoded = pybase64.b64decode(secret.encode("utf-8")).decode("utf-8")
    except Exception:
        messagebox.showwarning("Warning", "Cannot decode text!")
        return

    if decoded.startswith(password + ":"):
        original = decoded[len(password) + 1:]
        text.delete('1.0', END)
        text.insert(END, original)
    else:
        messagebox.showwarning("Incorrect!", "Incorrect password!")

def save_and_encrypt():
    encrypt()
    save_as_text_file()

button=Button(text="Save & Encrypt", bg="white", fg="black",width=10,command=save_and_encrypt)
button.place(x=80, y=500)

button_2=Button(text="Decrypt", bg="white", fg="black",width=5,command=decrypt)
button_2.place(x=90, y=500)
button_2.place(x=102, y=530)

my_pic=Image.open("image.png")
resized=my_pic.resize((100,100))
new_pic=ImageTk.PhotoImage(resized)
my_label=Label(window, image=new_pic)
my_label.pack(pady=20)


window.mainloop()