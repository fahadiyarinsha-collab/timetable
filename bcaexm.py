import tkinter as tk

def add_row():
    s = subject.get()
    d = date.get()
    t = time.get()

    if s and d and t:
        row = len(rows) + 1
        rows.append((s, d, t))

        tk.Label(table, text=s, width=20, borderwidth=1, relief="solid").grid(row=row, column=0)
        tk.Label(table, text=d, width=20, borderwidth=1, relief="solid").grid(row=row, column=1)
        tk.Label(table, text=t, width=20, borderwidth=1, relief="solid").grid(row=row, column=2)

        subject.delete(0, tk.END)
        date.delete(0, tk.END)
        time.delete(0, tk.END)

root = tk.Tk()
root.title("BCA Timetable")
root.geometry("600x400")   # 👈 important (forces window visible)

rows = []

tk.Label(root, text="BCA EXAM TIME TABLE", font=("Arial", 14)).pack()

frame = tk.Frame(root)
frame.pack()

tk.Label(frame, text="Subject").grid(row=0, column=0)
subject = tk.Entry(frame)
subject.grid(row=0, column=1)

tk.Label(frame, text="Date").grid(row=1, column=0)
date = tk.Entry(frame)
date.grid(row=1, column=1)

tk.Label(frame, text="Time").grid(row=2, column=0)
time = tk.Entry(frame)
time.grid(row=2, column=1)

tk.Button(root, text="Add", command=add_row).pack()

table = tk.Frame(root)
table.pack()

tk.Label(table, text="Subject", width=20, borderwidth=1, relief="solid").grid(row=0, column=0)
tk.Label(table, text="Date", width=20, borderwidth=1, relief="solid").grid(row=0, column=1)
tk.Label(table, text="Time", width=20, borderwidth=1, relief="solid").grid(row=0, column=2)

root.mainloop()