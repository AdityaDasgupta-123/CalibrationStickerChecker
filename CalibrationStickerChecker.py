import tkinter as tk
from datetime import datetime

class CalibrationStickerChecker(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calibration Sticker Checker [Python Tkinter]")
        self.geometry("840x520")
        self.configure(bg="#F0F4F8")
        self.resizable(False, False)

        # Instrument Batch Data
        self.instruments = [
            {"id": "Caliper #01", "due_date": "2026-08-15"},
            {"id": "Micrometer #04", "due_date": "2026-05-10"},
            {"id": "Pressure Gauge #12", "due_date": "2026-07-01"}
        ]

        self._build_ui()
        self._refresh_list()

    def _build_ui(self):
        header = tk.Frame(self, bg="#F0F4F8")
        header.pack(fill=tk.X, padx=24, pady=(20, 10))

        tk.Label(
            header, text="Calibration Sticker Checker Lab",
            font=("Segoe UI", 16, "bold"), fg="#1E293B", bg="#F0F4F8"
        ).pack(anchor="w")
        tk.Label(
            header, text="Type an audit review date and run the check to flag instruments past their calibration due date.",
            font=("Segoe UI", 10), fg="#64748B", bg="#F0F4F8"
        ).pack(anchor="w", pady=(2, 0))

        workspace = tk.Frame(self, bg="#F0F4F8")
        workspace.pack(fill=tk.BOTH, expand=True, padx=24, pady=(0, 10))

        # Left Column: Instrument Status List
        list_container = tk.Frame(workspace, bg="white", relief=tk.SOLID, bd=1, padx=20, pady=20)
        list_container.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 16), pady=10)

        tk.Label(
            list_container, text="Instrument Calibration Status Board", font=("Segoe UI", 11, "bold"),
            fg="#1E293B", bg="white"
        ).pack(anchor="w", pady=(0, 12))

        self.list_frame = tk.Frame(list_container, bg="white")
        self.list_frame.pack(fill=tk.BOTH, expand=True)

        # Right Column: Date Entry & Controls Panel
        right_panel = tk.Frame(workspace, bg="white", relief=tk.SOLID, bd=1, width=280, padx=16, pady=16)
        right_panel.pack(side=tk.LEFT, fill=tk.BOTH, pady=10)
        right_panel.pack_propagate(False)

        tk.Label(
            right_panel, text="Audit Settings", font=("Segoe UI", 11, "bold"),
            fg="#1E293B", bg="white"
        ).pack(anchor="w", pady=(0, 12))

        date_box = tk.Frame(right_panel, bg="#F8FAFC", relief=tk.SOLID, bd=1, padx=10, pady=10)
        date_box.pack(fill=tk.X, pady=(0, 16))

        tk.Label(
            date_box, text="Review Date (YYYY-MM-DD):", font=("Segoe UI", 9, "bold"),
            fg="#475569", bg="#F8FAFC"
        ).pack(anchor="w", pady=(0, 4))

        self.date_entry = tk.Entry(date_box, font=("Segoe UI", 10))
        self.date_entry.insert(0, "2026-06-01") # Default initial test date
        self.date_entry.pack(fill=tk.X, pady=(0, 4))

        tk.Button(
            right_panel, text="Run Calibration Audit", command=self._refresh_list,
            bg="#3B82F6", fg="white", font=("Segoe UI", 9, "bold"),
            relief=tk.FLAT, pady=6, cursor="hand2"
        ).pack(fill=tk.X)

        self.feedback_lbl = tk.Label(
            right_panel, text="Status: Ready for audit.", font=("Segoe UI", 9),
            fg="#64748B", bg="white", wraplength=240, justify="left"
        )
        self.feedback_lbl.pack(anchor="w", pady=(16, 0))

    def _refresh_list(self):
        for w in self.list_frame.winfo_children():
            w.destroy()

        date_str = self.date_entry.get().strip()
        try:
            current_dt = datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError:
            self.feedback_lbl.config(text="⚠️ Invalid date format! Please use YYYY-MM-DD.", fg="#EF4444")
            return

        self.feedback_lbl.config(text=f"Audit completed for {date_str}.", fg="#10B981")

        for inst in self.instruments:
            due_dt = datetime.strptime(inst["due_date"], "%Y-%m-%d")
            is_expired = current_dt > due_dt

            bg_color = "#FEE2E2" if is_expired else "#D1FAE5"
            border_color = "#EF4444" if is_expired else "#10B981"
            status_text = "❌ CALIBRATION OVERDUE (Quarantine)" if is_expired else "✅ VALID (Compliant)"

            card = tk.Frame(self.list_frame, bg=bg_color, relief=tk.SOLID, bd=1, padx=12, pady=10)
            card.pack(fill=tk.X, pady=6)

            tk.Label(
                card, text=f"{inst['id']} — Due: {inst['due_date']}", font=("Segoe UI", 10, "bold"),
                fg="#1E293B", bg=bg_color
            ).pack(anchor="w")

            tk.Label(
                card, text=status_text, font=("Segoe UI", 9, "bold"),
                fg=border_color, bg=bg_color
            ).pack(anchor="w", pady=(2, 0))

if __name__ == "__main__":
    CalibrationStickerChecker().mainloop()