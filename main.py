from tkinter import *
from tkinter import messagebox
import random
import pyperclip
import json
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def Generate_Password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)



    password_letter = [random.choice(letters) for char in range(nr_letters)]
    password_symbol = [random.choice(symbols) for char in range(nr_symbols)]
    password_number = [random.choice(numbers) for char in range(nr_numbers)]

    password_list = password_letter + password_number +password_symbol

    random.shuffle(password_list)


    password = "".join(password_list)
   

    password_entry.insert(0,f"{password}")
    pyperclip.copy(password)

# ---------------------------- SAVE PASSWORD ------------------------------- #
def save_password():
    new_dict = {name_entry.get():{
        "email":email_entry.get(),
        "password":password_entry.get()
    }
    }
    if len(name_entry.get()) == 0 or len(password_entry.get()) == 0:
        messagebox.showinfo(message="plaese don't leave any field empty")
    else:
        is_ok = messagebox.askokcancel(title=name_entry.get(), message=f"these are the details entered:\n Email : {email_entry.get()}\nPassword : {password_entry.get()}")
        if is_ok:
            try:
                with open("password_manager.json", "r") as file:
                    data = json.load(file)
                    data.update(new_dict)
            except FileNotFoundError:
                with open("password_manager.json","w") as file:
                    json.dump(new_dict,file,indent=4)
            else:
                with open("password_manager.json", 'w') as file:
                    json.dump(data,file,indent=4)
                    
            finally:
                name_entry.delete(0,END)
                password_entry.delete(0,END)


# def show():
#     with open("password_manager.txt") as file:
#         if name_entry.get() in file.read():
#             print("found")
#         else:
#             print("not found")





#_____________________________search password___________________________#
def search_password():
    website = name_entry.get()
    try:
        with open("password_manager.json", 'r') as file:
            data = json.load(file)
    except FileNotFoundError:
        messagebox.showinfo(title="Error", message=f"No file exists")
    else:
        if website in data:
            messagebox.showinfo(title=website, message=f"Email : {data[website]["email"]}\nPassword : {data[website]["password"]}")
        else:
            messagebox.showinfo(title="Error", message=f"No details for {website} exists")
# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("password manager")
window.config(padx=20,pady=20)


canvas = Canvas(width=200,height=200)
pass_image = PhotoImage(file = "logo.png")
canvas.create_image(100,100, image = pass_image)
canvas.grid(column=1,row=0)

name_label = Label(text="website:")
name_label.grid(column=0,row=1)
name_entry = Entry(width=18)
name_entry.grid(column=1,row=1)
name_entry.focus()

search_button = Button(text="Search",width=13,command=search_password)
search_button.grid(column=2,row=1)

email_label = Label(text="Email/UserName:")
email_label.grid(column=0,row=2)
email_entry = Entry(width=35)
email_entry.grid(column=1,row=2,columnspan=2)
email_entry.insert(0,"biniamzemenfes2@gmail.com")# use 0 for the start and END to add text at the end

password_label = Label(text="Password :")
password_label.grid(column=0,row=3)
password_entry = Entry(width=18)
password_entry.grid(column=1,row=3)

button = Button(text="Generate Password", command=Generate_Password)
button.grid(column=2,row=3)

add_button = Button(text="Add",width=36, command=save_password)
add_button.grid(column=1,row=4,columnspan=2)


window.mainloop()