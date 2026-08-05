import tkinter as tk
import time

class DigitalClock:
    def __init__(self, root):
        self.root = root
        self.root.title("Digital Clock")
        self.root.geometry("500x220")
        self.root.configure(bg="#1A1A1A")  # Dark charcoal background
        self.root.resizable(False, False)   # Keep window size fixed

        # Container frame to center elements nicely
        self.frame = tk.Frame(self.root, bg="#1A1A1A")
        self.frame.place(relx=0.5, rely=0.5, anchor="center")

        # Time Display (Large, Electric Cyan text)
        self.time_label = tk.Label(
            self.frame, 
            font=("Segoe UI", 50, "bold"), 
            bg="#1A1A1A", 
            fg="#00E5FF"
        )
        self.time_label.pack()

        # Date Display (Smaller, Muted Grey text)
        self.date_label = tk.Label(
            self.frame, 
            font=("Segoe UI", 14), 
            bg="#1A1A1A", 
            fg="#A0A0A0"
        )
        self.date_label.pack(pady=(10, 0))

        # Start the clock loop
        self.update_clock()

    def update_clock(self):
        # Fetch current time in 12-hour format with AM/PM
        time_string = time.strftime("%I:%M:%S %p")
        # Fetch current day and date
        date_string = time.strftime("%A | %b %d, %Y")
        
        # Update text on the GUI labels
        self.time_label.config(text=time_string)
        self.date_label.config(text=date_string)
        
        # Refresh every 200 milliseconds for perfect sync
        self.root.after(200, self.update_clock)

# Launch the application
if __name__ == "__main__":
    root = tk.Tk()
    app = DigitalClock(root)
    root.mainloop()
#version3
print("MYTHILY 24MIS0303 AGILE")