import tkinter as tk
import random
import time

class MemoryGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Gra Memory")
        
     
        self.control_frame = tk.Frame(root)
        self.control_frame.pack(pady=10)

        tk.Label(self.control_frame, text="Wybierz poziom trudności:").pack(side=tk.LEFT)
        self.difficulty = tk.StringVar(value="8")
        tk.OptionMenu(self.control_frame, self.difficulty, "8", "18", "32").pack(side=tk.LEFT)
        tk.Button(self.control_frame, text="Nowa gra", command=self.new_game).pack(side=tk.LEFT)

        
        self.status = tk.Label(root, text="Ruchy: 0 | Czas: 0s")
        self.status.pack()

        self.board = tk.Frame(root)
        self.board.pack()


        self.cards = []
        self.buttons = []
        self.flipped = []
        self.moves = 0
        self.start_time = None

    def new_game(self):
        pairs = int(self.difficulty.get())
        values = list(range(pairs)) * 2
        random.shuffle(values)
        self.cards = values
        self.moves = 0
        self.flipped = []
        self.start_time = time.time()

       
        for widget in self.board.winfo_children():
            widget.destroy()
        self.buttons = []

        
        cols = 8  
        for i, val in enumerate(values):
            btn = tk.Button(self.board, text="?", width=6, height=3,
                            command=lambda i=i: self.flip(i))
            btn.grid(row=i//cols, column=i%cols)
            self.buttons.append(btn)

        self.update_status()
        self.update_timer()

    def flip(self, index):
        if index in self.flipped or len(self.flipped) == 2:
            return
        self.buttons[index].config(text=str(self.cards[index]))
        self.flipped.append(index)

        if len(self.flipped) == 2:
            self.root.after(1000, self.check_match)

    def check_match(self):
        a, b = self.flipped
        if self.cards[a] != self.cards[b]:
            self.buttons[a].config(text="?")
            self.buttons[b].config(text="?")
        self.flipped = []
        self.moves += 1
        self.update_status()

     
        if all(self.buttons[i].cget("text") != "?" for i in range(len(self.cards))):
            elapsed = int(time.time() - self.start_time)
            self.status.config(text=f"Wygrana! Ruchy: {self.moves} | Czas: {elapsed}s")

    def update_status(self):
        elapsed = int(time.time() - self.start_time) if self.start_time else 0
        self.status.config(text=f"Ruchy: {self.moves} | Czas: {elapsed}s")

    def update_timer(self):
        self.update_status()
        self.root.after(1000, self.update_timer)



if __name__ == "__main__":
    root = tk.Tk()
    game = MemoryGame(root)
    root.mainloop()