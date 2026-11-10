
import tkinter as tk
import random

# Generate a simulated alert every 20 seconds
INTERVAL_MS = 20_000

SCENARIOS = [
    ("Normal file activity", 5),
    ("Suspicious file activity", 55),
    ("Ransomware-like simulation", 90),
    ("Suspicious process event", 65),
    ("Mock startup modification", 75),
]


class SecuritySimulator:

    def __init__(self, root):
        self.root = root

        # Hide the main application window
        self.root.withdraw()

        self.running = True
        self.closing = False
        self.timer_id = None
        self.alert_windows = []

        # First simulated alert after 2 seconds
        self.root.after(2000, self.timer_tick)

    def show_simulated_alert(self, name, level, score):

        if self.closing:
            return

        alert = tk.Toplevel(self.root)
        self.alert_windows.append(alert)

        alert.title("Fike-Virus - Simulated Alert")
        alert.geometry("520x320")
        alert.resizable(False, False)
        alert.configure(bg="#171717")
        alert.attributes("-topmost", True)

        colors = {
            "LOW": "#22c55e",
            "MEDIUM": "#f59e0b",
            "HIGH": "#ef4444"
        }

        # Alert heading
        tk.Label(
            alert,
            text="SIMULATED WINDOWS SECURITY ALERT",
            bg="#b91c1c",
            fg="white",
            font=("Segoe UI", 15, "bold"),
            pady=15
        ).pack(fill="x")

        # Event name
        tk.Label(
            alert,
            text=name,
            bg="#171717",
            fg="white",
            font=("Segoe UI", 16, "bold"),
            wraplength=450
        ).pack(pady=20)

        # Risk level
        tk.Label(
            alert,
            text=f"Risk Level: {level}",
            bg="#171717",
            fg=colors[level],
            font=("Segoe UI", 15, "bold")
        ).pack(pady=5)

        # Risk score
        tk.Label(
            alert,
            text=f"Risk Score: {score}/100",
            bg="#171717",
            fg="white",
            font=("Segoe UI", 13)
        ).pack(pady=5)

        # Educational safety notice
        tk.Label(
            alert,
            text="Educational simulation only.\nNo real threat has been detected.",
            bg="#171717",
            fg="#d1d5db",
            font=("Segoe UI", 10),
            justify="center"
        ).pack(pady=12)

        # Dismiss button
        tk.Button(
            alert,
            text="Dismiss",
            command=alert.destroy,
            bg="#b91c1c",
            fg="white",
            activebackground="#991b1b",
            activeforeground="white",
            font=("Segoe UI", 10, "bold"),
            padx=25,
            pady=8
        ).pack()

        # Center alert on screen
        alert.update_idletasks()

        width = 520
        height = 320

        x = (alert.winfo_screenwidth() - width) // 2
        y = (alert.winfo_screenheight() - height) // 2

        alert.geometry(f"{width}x{height}+{x}+{y}")

        alert.lift()

        # Release topmost after initial display
        alert.after(
            1500,
            lambda: (
                alert.attributes("-topmost", False)
                if alert.winfo_exists() else None
            )
        )

    def simulate_event(self):

        if self.closing:
            return

        name, score = random.choice(SCENARIOS)

        if score >= 70:
            level = "HIGH"
        elif score >= 40:
            level = "MEDIUM"
        else:
            level = "LOW"

        self.show_simulated_alert(name, level, score)

    def timer_tick(self):

        if self.closing or not self.running:
            return

        self.simulate_event()

        # Schedule next alert after 20 seconds
        self.timer_id = self.root.after(
            INTERVAL_MS,
            self.timer_tick
        )

    def close(self):

        if self.closing:
            return

        self.closing = True
        self.running = False

        if self.timer_id is not None:
            self.root.after_cancel(self.timer_id)

        self.root.destroy()


if __name__ == "__main__":

    window = tk.Tk()

    app = SecuritySimulator(window)

    window.protocol("WM_DELETE_WINDOW", app.close)

    window.mainloop()
