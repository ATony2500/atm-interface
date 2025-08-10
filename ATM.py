from tkinter import *

def depositFrame(parent, w, h):
    frame = Frame(parent, bg="#9B654B")
    label = Label(frame, text="Deposit Action", bg="#9B654B", fg="black", font=("Algerian", int(0.02*h), "bold"))
    label.pack(pady=10, fill=X)
    # Add input field and button
    amount_label = Label(frame, text="Enter Amount:", bg="#9B654B", fg="black", font=("Algerian", 12))
    amount_label.pack(pady=5)
    amount_entry = Entry(frame, font=("Algerian", 12))
    amount_entry.pack(pady=5)
    submit_button = Button(frame, text="Submit", bg="black", fg="white", font=("Algerian", 12), command=lambda: print(f"Deposited: {amount_entry.get()}"))
    submit_button.pack(pady=5)
    return frame

def withdrawalFrame(parent, w, h):
    frame = Frame(parent, bg="#9B654B")
    label = Label(frame, text="Withdrawal Action", bg="#9B654B", fg="black", font=("Algerian", int(0.02*h), "bold"))
    label.pack(pady=10, fill=X)
    return frame

def balanceFrame(parent, w, h):
    frame = Frame(parent, bg="#9B654B")
    label = Label(frame, text="Balance Action", bg="#9B654B", fg="black", font=("Algerian", int(0.02*h), "bold"))
    label.pack(pady=10, fill=X)
    return frame

def transferFrame(parent, w, h):
    frame = Frame(parent, bg="#9B654B")
    label = Label(frame, text="Transfer Action", bg="#9B654B", fg="black", font=("Algerian", int(0.02*h), "bold"))
    label.pack(pady=10, fill=X)
    return frame

def logoutFrame(parent, w, h):
    frame = Frame(parent, bg="#9B654B")
    label = Label(frame, text="Logout Action", bg="#9B654B", fg="black", font=("Algerian", int(0.02*h), "bold"))
    label.pack(pady=10, fill=X)
    return frame

def changeframe(framelist, idx):
    frame = framelist[idx]
    frame.tkraise()

def makeactive(buttonsList, idx):
    for i in buttonsList:
        i.config(bg="black")
    buttonsList[idx].config(bg="grey")
    changeframe(frames, idx)

def resize_frames(event=None):
    # Get current window size
    w = window.winfo_width()
    h = window.winfo_height()
    
    # Update frame sizes
    frame1.config(height=int(0.15*h))
    frame2.config(width=int(0.2*w))
    frame3.config(width=int(0.8*w), height=int(0.85*h))
    mainFrame.config(width=int(0.8*w), height=int(0.85*h))
    
    # Update font sizes
    label1.config(font=("Algerian", int(0.04*h), "bold"))
    label2.config(font=("Algerian", int(0.015*h), "bold"))
    label3.config(font=("Algerian", int(0.02*h), "bold"))
    label4.config(font=("Algerian", int(0.015*h), "bold"))
    for btn in btns:
        btn.config(font=("Algerian", int(0.015*h)), width=0, height=0)  # Reset width/height for dynamic sizing
    for frame in frames:
        frame.config(width=int(0.8*w), height=int(0.85*h))
        for child in frame.winfo_children():
            if isinstance(child, Label):
                child.config(font=("Algerian", int(0.02*h), "bold"))

# Initialize window
window = Tk()
window.title("GTB ATM")

# Set initial window size to 80% of screen
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()
w = int(0.8 * screen_width)
h = int(0.8 * screen_height)
window.geometry(f"{w}x{h}")

# Create frames
frame1 = Frame(window, height=int(0.15*h), bg="#663300")
label1 = Label(frame1, text="ATM", bg="#663300", fg="white", font=("Algerian", int(0.04*h), "bold"))
frame2 = Frame(window, width=int(0.2*w), bg="#6B2505")
frame3 = Frame(window, width=int(0.8*w), height=int(0.85*h), bg="#9B654B")
mainFrame = Frame(frame3, width=int(0.8*w), height=int(0.85*h), bg="#9B654B")
label2 = Label(frame2, text="Services", bg="#6B2505", fg="white", font=("Algerian", int(0.015*h), "bold"))
label3 = Label(mainFrame, text="WELCOME", bg="#9B654B", fg="white", font=("Algerian", int(0.02*h), "bold"))
label4 = Label(mainFrame, text="Select a service to Continue", bg="#9B654B", fg="white", font=("Algerian", int(0.015*h), "bold"))

# Create buttons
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

# Pack widgets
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

# Disable propagation
frame1.propagate(0)
frame2.propagate(0)
frame3.propagate(0)
mainFrame.propagate(0)

# Create service frames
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

# Bind resize event
window.bind("<Configure>", resize_frames)

# Configure grid weights for responsiveness
frame3.grid_rowconfigure(0, weight=1)
frame3.grid_columnconfigure(0, weight=1)

window.mainloop()