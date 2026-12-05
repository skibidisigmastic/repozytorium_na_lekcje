#  gra zgadywanie
import tkinter as tk
import random

class NumberGuessingGame:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Zgadnij liczbę")
        self.number = random.randint(1, 100)
        self.attempts = 0
        self.guess = None

        self.label = tk.Label(self.root, text="Zgadnij liczbę od 1 do 100")
        self.label.pack()

        self.entry = tk.Entry(self.root)
        self.entry.pack()

        self.button = tk.Button(self.root, text="Sprawdź", command=self.check_guess)
        self.button.pack()

    def check_guess(self):
        try:
            self.guess = int(self.entry.get())
            self.attempts += 1

            if self.guess < self.number:
                self.label.config(text="Za mało!")
            elif self.guess > self.number:
                self.label.config(text="Za dużo!")
            else:
                self.label.config(text=f"Gratulacje! Zgadłeś liczbę {self.number} w {self.attempts} próbach.")
                self.button.config(state="disabled")
        except ValueError:
            self.label.config(text="Proszę wpisać poprawną liczbę!")

    def run(self):
        self.root.mainloop()

# start gry
if __name__ == "__main__":
    game = NumberGuessingGame()
    game.run()

#koniec gry i wyniki
end_message = f"Gra zakończona. Liczba prób: {game.attempts}. Wylosowana liczba: {game.number}."   
print(end_message)
