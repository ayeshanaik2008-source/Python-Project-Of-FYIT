import tkinter as tk
from tkinter import messagebox
import cia

# get data from CIA
df, before_columns, after_columns = cia.get_processed_data()

# ==============================
# GUI SETUP
# ==============================

root = tk.Tk()
root.title("Water Consumption Analysis System")
root.geometry("1000x600")
root.configure(bg="#f0f8ff")

# Frames
main_frame = tk.Frame(root, bg="#f0f8ff")
before_frame = tk.Frame(root, bg="#fffacd")
after_frame = tk.Frame(root, bg="#e6ffe6")

main_frame.pack(fill="both", expand=True)

# ==============================
# FUNCTIONS
# ==============================

def show_main():
    before_frame.pack_forget()
    after_frame.pack_forget()
    main_frame.pack(fill="both", expand=True)

def open_before():
    main_frame.pack_forget()
    after_frame.pack_forget()
    before_frame.pack(fill="both", expand=True)

def open_after():
    main_frame.pack_forget()
    before_frame.pack_forget()
    after_frame.pack(fill="both", expand=True)

def show_before_data():
    text_before.delete("1.0", tk.END)
    text_before.insert(tk.END, "===== BEFORE OPTIMIZATION =====\n\n")
    text_before.insert(tk.END, df[before_columns].to_string(index=False))

def show_after_data():
    text_after.delete("1.0", tk.END)
    text_after.insert(tk.END, "===== AFTER OPTIMIZATION =====\n\n")
    text_after.insert(tk.END, df[after_columns].to_string(index=False))



def open_before_graphs():
    cia.show_before_charts()

def open_after_graphs():
    cia.show_after_charts()

# ==============================
# BEFORE PAGE
# ==============================

tk.Label(before_frame,
         text="BEFORE OPTIMIZATION",
         font=("Arial", 18, "bold"),
         bg="#fffacd").pack(pady=10)

text_before = tk.Text(before_frame, wrap="none", height=20)
text_before.pack(fill="both", expand=True, padx=10, pady=10)

btn_frame1 = tk.Frame(before_frame, bg="#fffacd")
btn_frame1.pack(pady=10)

tk.Button(btn_frame1, text="Show Data",
          bg="green", fg="white",
          width=15, command=show_before_data).grid(row=0, column=0, padx=10)



tk.Button(btn_frame1, text="Show Graphs",
          bg="blue", fg="white",
          width=15, command=open_before_graphs).grid(row=0, column=1, padx=10)

tk.Button(btn_frame1, text="Back",
          bg="red", fg="white",
          width=15, command=show_main).grid(row=0, column=2, padx=10)

# ==============================
# AFTER PAGE
# ==============================

tk.Label(after_frame,
         text="AFTER OPTIMIZATION",
         font=("Arial", 18, "bold"),
         bg="#e6ffe6").pack(pady=10)

text_after = tk.Text(after_frame, wrap="none", height=20)
text_after.pack(fill="both", expand=True, padx=10, pady=10)

btn_frame2 = tk.Frame(after_frame, bg="#e6ffe6")
btn_frame2.pack(pady=10)

tk.Button(btn_frame2, text="Show Data",
          bg="green", fg="white",
          width=15, command=show_after_data).grid(row=0, column=0, padx=10)

# ⭐ GRAPH BUTTON ADDED

tk.Button(btn_frame2, text="Show Graphs",
          bg="blue", fg="white",
          width=15, command=open_after_graphs).grid(row=0, column=1, padx=10)

tk.Button(btn_frame2, text="Back",
          bg="red", fg="white",
          width=15, command=show_main).grid(row=0, column=2, padx=10)

# ==============================
# MAIN PAGE
# ==============================

tk.Label(main_frame,
         text="Water Consumption Analysis System",
         font=("Arial", 22, "bold"),
         bg="#f0f8ff").pack(pady=60)

tk.Button(main_frame,
          text="Before Optimization",
          width=30, height=2,
          bg="#ffcc00",
          command=open_before).pack(pady=20)

tk.Button(main_frame,
          text="After Optimization",
          width=30, height=2,
          bg="#00cc99",
          command=open_after).pack(pady=20)

root.mainloop()
