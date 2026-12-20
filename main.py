import tkinter as tk
import random

try:
    import winsound
    HAS_WINSOUND = True
except ImportError:
    HAS_WINSOUND = False

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe (Offline Mobile UI)")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        self.bg = "#90EE90"
        self.root.configure(bg=self.bg)

        self.player = "X"
        self.vs_ai = True
        self.sound = True
        self.over = False
        self.busy = False
        self.win_popup = None
        self.end_overlay = None
        self.btns = [[None]*3 for _ in range(3)]

        self.build_ui()

    def beep(self, f=600, d=70):
        if self.sound and HAS_WINSOUND:
            try:
                winsound.Beep(f, d)
            except Exception:
                pass

    def build_ui(self):
        # Top Header
        top = tk.Frame(self.root, bg=self.bg)
        top.pack(pady=15, fill="x", padx=18)

        self.lbl = tk.Label(top, text="Your Turn (X)", font=("Arial", 16, "bold"), bg=self.bg, fg="#004d00")
        self.lbl.pack(side="left")

        tk.Button(top, text="Settings", font=("Arial", 12, "bold"), bg="#ffffff", fg="#004d00",
                  padx=14, pady=6, command=self.open_settings).pack(side="right")

        # Mode Switcher (Touch Friendly)
        self.mode_btn = tk.Button(self.root, text="Mode: vs Computer (Tap to Switch)", font=("Arial", 12, "bold"),
                                  bg="#e8f8e8", fg="#004d00", padx=15, pady=8, command=self.switch_mode)
        self.mode_btn.pack(pady=6)

        # 3x3 Board
        self.grid_frame = tk.Frame(self.root, bg="#2e8b57", bd=5)
        self.grid_frame.pack(pady=15)

        for r in range(3):
            for c in range(3):
                b = tk.Button(self.grid_frame, text="", font=("Arial", 32, "bold"), width=4, height=2,
                              bg="#e8f8e8", activebackground="#c8ecc8",
                              command=lambda r=r, c=c: self.click(r, c))
                b.grid(row=r, column=c, padx=4, pady=4)
                self.btns[r][c] = b

        # Bottom Restart Button
        tk.Button(self.root, text="Restart Match", font=("Arial", 14, "bold"), bg="#006400",
                  fg="white", padx=30, pady=10, command=self.reset).pack(pady=12)

    def show_end_screen(self, result_text, color):
        """Match Win, Loss ya Draw ke baad screen par bada Restart button dikhata hai."""
        if self.end_overlay and self.end_overlay.winfo_exists():
            self.end_overlay.destroy()

        self.end_overlay = tk.Frame(self.root, bg="#ffffff", bd=4, relief="ridge")
        self.end_overlay.place(relx=0.5, rely=0.52, anchor="center", width=330, height=210)

        tk.Label(self.end_overlay, text="MATCH OVER", font=("Arial", 12, "bold"),
                 bg="#ffffff", fg="#555555").pack(pady=(18, 4))

        tk.Label(self.end_overlay, text=result_text, font=("Arial", 22, "bold"),
                 bg="#ffffff", fg=color).pack(pady=6)

        tk.Button(self.end_overlay, text="Restart Match", font=("Arial", 15, "bold"),
                  bg="#006400", fg="white", activebackground="#004d00", activeforeground="white",
                  padx=25, pady=10, command=self.reset).pack(pady=16)

    def switch_mode(self):
        self.vs_ai = not self.vs_ai
        self.mode_btn.config(text="Mode: vs Computer (Tap to Switch)" if self.vs_ai else "Mode: vs Friend (Tap to Switch)")
        if self.win_popup and self.win_popup.winfo_exists():
            self.s_mode.config(text="Mode: vs Computer" if self.vs_ai else "Mode: vs Friend")
        self.reset()

    def open_settings(self):
        if self.win_popup and self.win_popup.winfo_exists():
            self.win_popup.lift()
            return

        w = tk.Toplevel(self.root)
        self.win_popup = w
        w.title("Settings")
        w.geometry("300x310")
        w.resizable(False, False)
        w.configure(bg="#b2f2b2")
        w.transient(self.root)
        w.grab_set()

        tk.Label(w, text="Game Settings", font=("Arial", 16, "bold"), bg="#b2f2b2", fg="#004d00").pack(pady=14)

        self.s_snd = tk.Button(w, text=f"Sound: {'ON' if self.sound else 'OFF'}", font=("Arial", 12, "bold"),
                               width=18, pady=4, bg="#fff", fg="#004d00", command=self.toggle_sound)
        self.s_snd.pack(pady=6)

        self.s_mode = tk.Button(w, text="Mode: vs Computer" if self.vs_ai else "Mode: vs Friend",
                                font=("Arial", 12, "bold"), width=18, pady=4, bg="#fff", fg="#004d00", command=self.switch_mode)
        self.s_mode.pack(pady=6)

        tk.Button(w, text="Resume", font=("Arial", 12, "bold"), width=18, pady=4, bg="#2e8b57", fg="white",
                  command=self.resume).pack(pady=6)

        tk.Button(w, text="Restart Game", font=("Arial", 12, "bold"), width=18, pady=4, bg="#d9534f", fg="white",
                  command=self.restart_settings).pack(pady=6)

    def toggle_sound(self):
        self.sound = not self.sound
        if self.win_popup and self.win_popup.winfo_exists():
            self.s_snd.config(text=f"Sound: {'ON' if self.sound else 'OFF'}")
        if self.sound:
            self.beep(750, 70)

    def resume(self):
        if self.win_popup and self.win_popup.winfo_exists():
            self.win_popup.destroy()
            self.win_popup = None

    def restart_settings(self):
        self.resume()
        self.reset()

    def click(self, r, c):
        if self.over or self.busy or self.btns[r][c]["text"] != "":
            return
        self.move(r, c, self.player)
        if not self.over and self.vs_ai and self.player == "O":
            self.busy = True
            self.lbl.config(text="Computer Thinking...")
            self.root.after(350, self.ai_turn)

    def move(self, r, c, p):
        b = self.btns[r][c]
        b.config(text=p, fg="#d9534f" if p == "X" else "#0275d8")
        self.beep(700 if p == "X" else 500, 70)

        if self.won(p):
            self.over = True
            if self.vs_ai and p == "X":
                msg, col = "You Won! 🎉", "#008000"
            elif self.vs_ai and p == "O":
                msg, col = "You Lost! 🤖", "#d9534f"
            else:
                msg, col = f"Player {p} Won! 🎉", "#008000"
            self.lbl.config(text=msg)
            self.beep(1000 if p == "X" else 300, 250)
            self.show_end_screen(msg, col)
        elif all(self.btns[i][j]["text"] != "" for i in range(3) for j in range(3)):
            self.over = True
            self.lbl.config(text="Match Draw! 🤝")
            self.beep(350, 250)
            self.show_end_screen("Match Draw! 🤝", "#e67e22")
        else:
            self.player = "O" if p == "X" else "X"
            self.lbl.config(text=("Your Turn (X)" if self.player == "X" else "Computer's Turn (O)") if self.vs_ai else f"Player {self.player}'s Turn")

    def ai_turn(self):
        try:
            if not self.over:
                empty = [(r, c) for r in range(3) for c in range(3) if self.btns[r][c]["text"] == ""]
                pick = None
                for target in ("O", "X"):
                    for r, c in empty:
                        self.btns[r][c]["text"] = target
                        if self.won(target):
                            pick = (r, c)
                        self.btns[r][c]["text"] = ""
                        if pick:
                            break
                    if pick:
                        break
                if not pick:
                    pick = (1, 1) if (1, 1) in empty else random.choice(empty)
                self.move(pick[0], pick[1], "O")
        finally:
            self.busy = False

    def won(self, p):
        b = self.btns
        for i in range(3):
            if b[i][0]["text"] == b[i][1]["text"] == b[i][2]["text"] == p: return True
            if b[0][i]["text"] == b[1][i]["text"] == b[2][i]["text"] == p: return True
        return (b[0][0]["text"] == b[1][1]["text"] == b[2][2]["text"] == p) or (b[0][2]["text"] == b[1][1]["text"] == b[2][0]["text"] == p)

    def reset(self):
        if self.end_overlay and self.end_overlay.winfo_exists():
            self.end_overlay.destroy()
            self.end_overlay = None
        self.player, self.over, self.busy = "X", False, False
        self.lbl.config(text="Your Turn (X)" if self.vs_ai else "Player X's Turn")
        for r in range(3):
            for c in range(3):
                self.btns[r][c].config(text="")
        self.beep(600, 60)

root = tk.Tk()
TicTacToe(root)
root.mainloop()