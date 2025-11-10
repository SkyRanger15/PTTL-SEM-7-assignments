import tkinter as tk
from tkinter import messagebox # We'll use this for one of the display options

# --- 1. Create the main window ---
root = tk.Tk()
root.title("My Simple Form")
root.geometry("400x250") # Set the window size (width x height)


# --- 2. Define the function the button will call ---
def submit_data():
    """
    This function is called when the button is pressed.
    It gets the text from the Entry widgets and displays it.
    """
    # Get the text from the entry widgets using .get()
    name = entry_name.get()
    email = entry_email.get()

    # --- Display the submitted data (Option 1: In a Label) ---
    # Update the text of the 'result_label'
    result_text = f"Submitted Name: {name}, Email: {email}"
    result_label.config(text=result_text)

    # --- Display the submitted data (Option 2: In a Popup) ---
    # Uncomment the line below to show a popup instead
    # messagebox.showinfo("Submitted Data", result_text)
    
    # Clear the entry boxes after submission
    entry_name.delete(0, 'end')
    entry_email.delete(0, 'end')


# --- 3. Create and place the widgets ---
# We use .grid() to arrange them in rows and columns
# 'sticky="w"' aligns the widget to the West (left)

# --- Name ---
label_name = tk.Label(root, text="Name:")
label_name.grid(row=0, column=0, padx=10, pady=10, sticky="w")

entry_name = tk.Entry(root, width=40)
entry_name.grid(row=0, column=1, padx=10, pady=10)

# --- Email ---
label_email = tk.Label(root, text="Email:")
label_email.grid(row=1, column=0, padx=10, pady=10, sticky="w")

entry_email = tk.Entry(root, width=40)
entry_email.grid(row=1, column=1, padx=10, pady=10)

# --- Submit Button ---
# The 'command' argument links the button to our 'submit_data' function
submit_button = tk.Button(root, text="Submit", command=submit_data)
submit_button.grid(row=2, column=1, padx=10, pady=20, sticky="e")       # 'e' = East (right)

# --- Result Display Label ---
# This label is initially empty and will be updated by our function
result_label = tk.Label(root, text="")
result_label.grid(row=3, column=0, columnspan=2, padx=10, pady=10)


# --- 4. Start the main event loop ---
# This line tells Tkinter to open the window and wait for
# user interaction (like clicks or typing).
root.mainloop()