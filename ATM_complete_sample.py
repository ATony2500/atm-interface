from tkinter import *
from tkinter import messagebox

# Mock balance for demonstration
account_balance = 1000.00
balance_label = None  # Global reference to balance label

def depositFrame(parent, w, h):
    frame = Frame(parent, bg="#9B654B")
    label = Label(frame, text="Deposit Action", bg="#9B654B", fg="black", font=("Algerian", int(0.02*h), "bold"))
    amount_label = Label(frame, text="Enter Amount:", bg="#9B654B", fg="black", font=("Algerian", int(0.015*h)))
    amount_entry = Entry(frame, font=("Algerian", int(0.015*h)))
    submit_button = Button(frame, text="Submit", bg="black", fg="white", font=("Algerian", int(0.015*h)),
                          command=lambda: deposit_action(amount_entry))
    label.pack(pady=10, fill=X)
    amount_label.pack(pady=5, fill=X)
    amount_entry.pack(pady=5, fill=X, padx=20)
    submit_button.pack(pady=5, fill=X, padx=20)
    return frame

def withdrawalFrame(parent, w, h):
    frame = Frame(parent, bg="#9B654B")
    label = Label(frame, text="Withdrawal Action", bg="#9B654B", fg="black", font=("Algerian", int(0.02*h), "bold"))
    amount_label = Label(frame, text="Enter Amount:", bg="#9B654B", fg="black", font=("Algerian", int(0.015*h)))
    amount_entry = Entry(frame, font=("Algerian", int(0.015*h)))
    submit_button = Button(frame, text="Submit", bg="black", fg="white", font=("Algerian", int(0.015*h)),
                          command=lambda: withdraw_action(amount_entry))
    label.pack(pady=10, fill=X)
    amount_label.pack(pady=5, fill=X)
    amount_entry.pack(pady=5, fill=X, padx=20)
    submit_button.pack(pady=5, fill=X, padx=20)
    return frame

def balanceFrame(parent, w, h):
    global balance_label
    frame = Frame(parent, bg="#9B654B")
    label = Label(frame, text="Balance Inquiry", bg="#9B654B", fg="black", font=("Algerian", int(0.02*h), "bold"))
    balance_label = Label(frame, text=f"Current Balance: ${account_balance:.2f}", bg="#9B654B", fg="white",
                         font=("Algerian", int(0.015*h)))
    label.pack(pady=10, fill=X)
    balance_label.pack(pady=5, fill=X)
    return frame

def transferFrame(parent, w, h):
    frame = Frame(parent, bg="#9B654B")
    label = Label(frame, text="Transfer Action", bg="#9B654B", fg="black", font=("Algerian", int(0.02*h), "bold"))
    account_label = Label(frame, text="Recipient Account:", bg="#9B654B", fg="black", font=("Algerian", int(0.015*h)))
    account_entry = Entry(frame, font=("Algerian", int(0.015*h)))
    amount_label = Label(frame, text="Enter Amount:", bg="#9B654B", fg="black", font=("Algerian", int(0.015*h)))
    amount_entry = Entry(frame, font=("Algerian", int(0.015*h)))
    submit_button = Button(frame, text="Submit", bg="black", fg="white", font=("Algerian", int(0.015*h)),
                          command=lambda: transfer_action(account_entry, amount_entry))
    label.pack(pady=10, fill=X)
    account_label.pack(pady=5, fill=X)
    account_entry.pack(pady=5, fill=X, padx=20)
    amount_label.pack(pady=5, fill=X)
    amount_entry.pack(pady=5, fill=X, padx=20)
    submit_button.pack(pady=5, fill=X, padx=20)
    return frame

def logoutFrame(parent, w, h):
    frame = Frame(parent, bg="#9B654B")
    label = Label(frame, text="Logout", bg="#9B654B", fg="black", font=("Algerian", int(0.02*h), "bold"))
    logout_button = Button(frame, text="Confirm Logout", bg="black", fg="white", font=("Algerian", int(0.015*h)),
                           command=logout_action)
    label.pack(pady=10, fill=X)
    logout_button.pack(pady=5, fill=X, padx=20)
    return frame

def deposit_action(entry):
    global account_balance, balance_label
    try:
        amount = float(entry.get())
        if amount > 0:
            account_balance += amount
            messagebox.showinfo("Success", f"Deposited ${amount:.2f}\nNew Balance: ${account_balance:.2f}")
            if balance_label and balance_label.winfo_ismapped():  # Update if Balance frame is visible
                balance_label.config(text=f"Current Balance: ${account_balance:.2f}")
        else:
            messagebox.showerror("Error", "Amount must be positive")
        entry.delete(0, END)
    except ValueError:
        messagebox.showerror("Error", "Invalid amount")

def withdraw_action(entry):
    global account_balance, balance_label
    try:
        amount = float(entry.get())
        if amount > 0:
            if amount <= account_balance:
                account_balance -= amount
                messagebox.showinfo("Success", f"Withdrew ${amount:.2f}\nNew Balance: ${account_balance:.2f}")
                if balance_label and balance_label.winfo_ismapped():
                    balance_label.config(text=f"Current Balance: ${account_balance:.2f}")
            else:
                messagebox.showerror("Error", "Insufficient funds")
        else:
            messagebox.showerror("Error", "Amount must be positive")
        entry.delete(0, END)
    except ValueError:
        messagebox.showerror("Error", "Invalid amount")

def transfer_action(account_entry, amount_entry):
    global account_balance, balance_label
    try:
        amount = float(amount_entry.get())
        account = account_entry.get()
        if not account:
            messagebox.showerror("Error", "Recipient account required")
            return
        if amount > 0:
            if amount <= account_balance:
                account_balance -= amount
                messagebox.showinfo("Success", f"Transferred ${amount:.2f} to {account}\nNew Balance: ${account_balance:.2f}")
                if balance_label and balance_label.winfo_ismapped():
                    balance_label.config(text=f"Current Balance: ${account_balance:.2f}")
            else:
                messagebox.showerror("Error", "Insufficient funds")
        else:
            messagebox.showerror("Error", "Amount must be positive")
        account_entry.delete(0, END)
        amount_entry.delete(0, END)
    except ValueError:
        messagebox.showerror("Error", "Invalid amount")

def logout_action():
    if messagebox.askyesno("Logout", "Are you sure you want to logout?"):
        window.destroy()

def changeframe(framelist, idx):
    global balance_label
    frame = framelist[idx]
    frame.tkraise()
    if idx == 2 and balance_label:  # Update balance label when Balance frame is raised
        balance_label.config(text=f"Current Balance: ${account_balance:.2f}")

def makeactive(buttonsList, idx):
    for i in buttonsList:
        i.config(bg="black")
    buttonsList[idx].config(bg="grey")
    changeframe(frames, idx)

def resize_frames(event=None):
    w = window.winfo_width()
    h = window.winfo_height()
    frame1.config(height=int(0.15*h))
    frame2.config(width=int(0.2*w))
    frame3.config(width=int(0.8*w), height=int(0.85*h))
    mainFrame.config(width=int(0.8*w), height=int(0.85*h))
    label1.config(font=("Algerian", int(0.04*h), "bold"))
    label2.config(font=("Algerian", int(0.015*h), "bold"))
    label3.config(font=("Algerian", int(0.02*h), "bold"))
    label4.config(font=("Algerian", int(0.015*h), "bold"))
    for btn in btns:
        btn.config(font=("Algerian", int(0.015*h)), width=0, height=0)
    for frame in frames:
        frame.config(width=int(0.8*w), height=int(0.85*h))
        for child in frame.winfo_children():
            if isinstance(child, Label) or isinstance(child, Button):
                child.config(font=("Algerian", int(0.015*h), "bold" if isinstance(child, Label) else ""))
            elif isinstance(child, Entry):
                child.config(font=("Algerian", int(0.015*h)))

window = Tk()
window.title("GTB ATM")
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()
w = int(0.8 * screen_width)
h = int(0.8 * screen_height)
window.geometry(f"{w}x{h}")
window.minsize(int(0.4 * screen_width), int(0.4 * screen_height))

frame1 = Frame(window, height=int(0.15*h), bg="#663300")
label1 = Label(frame1, text="ATM", bg="#663300", fg="white", font=("Algerian", int(0.04*h), "bold"))
frame2 = Frame(window, width=int(0.2*w), bg="#6B2505")
frame3 = Frame(window, width=int(0.8*w), height=int(0.85*h), bg="#9B654B")
mainFrame = Frame(frame3, width=int(0.8*w), height=int(0.85*h), bg="#9B654B")
label2 = Label(frame2, text="Services", bg="#6B2505", fg="white", font=("Algerian", int(0.015*h), "bold"))
label3 = Label(mainFrame, text="WELCOME", bg="#9B654B", fg="white", font=("Algerian", int(0.02*h), "bold"))
label4 = Label(mainFrame, text="Select a service to Continue", bg="#9B654B", fg="white", font=("Algerian", int(0.015*h), "bold"))

btnlabel = ["Deposit", "Withdraw", "Balance", "Transfer", "Logout"]
btns = []
for i in btnlabel:
    btn = Button(frame2, text=i, bg="black", fg="white", font=("Algerian", int(0.015*h)))
    btns.append(btn)
btns[0].config(command=lambda: makeactive(btns, 0))
btns[1].config(command=lambda: makeactive(btns, 1))
btns[2].config(command=lambda: makeactive(btns, 2))
btns[3].config(command=lambda: makeactive(btns, 3))
btns[4].config(command=lambda: makeactive(btns, 4))

label1.pack(pady=20, fill=X)
label2.pack(pady=10, fill=X)
label3.pack(pady=15, fill=X)
label4.pack(fill=X)
mainFrame.grid(row=0, column=0, sticky="nsew")
frame1.pack(fill=X)
for i in btns:
    i.pack(pady=5, fill=X)
frame2.pack(side=LEFT, fill=Y)
frame3.pack(side=LEFT, fill=BOTH, expand=True)

frame1.propagate(0)
frame2.propagate(0)
frame3.propagate(0)
mainFrame.propagate(0)

dep = depositFrame(frame3, w, h)
wid = withdrawalFrame(frame3, w, h)
bal = balanceFrame(frame3, w, h)
tran = transferFrame(frame3, w, h)
log = logoutFrame(frame3, w, h)
frames = [dep, wid, bal, tran, log]
for i in frames:
    i.grid(row=0, column=0, sticky="nsew")
    i.propagate(0)
mainFrame.tkraise()

window.bind("<Configure>", resize_frames)
frame3.grid_rowconfigure(0, weight=1)
frame3.grid_columnconfigure(0, weight=1)

window.mainloop()