import random
import tkinter as tk

CHOICES = ("rock", "paper", "scissors")
WINNING_RULES = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper",
}

root = tk.Tk()
root.title("Length Converter App")
root.geometry("400x400")


def play(user_choice: str) -> None:
  computer_choice = random.choice(CHOICES)

  if user_choice == computer_choice:
    outcome = "It's a tie!"
  elif WINNING_RULES[user_choice] == computer_choice:
    outcome = "You win!"
  else:
    outcome = "Computer wins!"

  result_label.config(
      text=(
          f"Your choice: {user_choice.capitalize()}\n"
          f"Computer's choice: {computer_choice.capitalize()}\n\n"
          f"{outcome}"
      )
  )


heading_label = tk.Label(
    root,
    text="Choose rock, paper, or scissors:",
    font=("Arial", 14, "bold"),
)
heading_label.pack(pady=20)

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

for option in CHOICES:
  btn = tk.Button(
      button_frame,
      text=option.capitalize(),
      width=10,
      font=("Arial", 11),
      command=lambda choice=option: play(choice),
  )
  btn.pack(side=tk.LEFT, padx=5)

result_label = tk.Label(
    root,
    text="Click a button to start playing.",
    font=("Arial", 12),
    justify=tk.CENTER,
)
result_label.pack(pady=35)

root.mainloop()