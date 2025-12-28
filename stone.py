import tkinter as tk
from tkinter import font
import random

class RockPaperScissorGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissor Game")
        self.root.geometry("500x600")
        self.root.configure(bg="#2C3E50")
        
        # Game variables
        self.player_score = 0
        self.computer_score = 0
        self.choices = ["Rock", "Paper", "Scissor"]
        
        # Custom fonts
        self.title_font = font.Font(family="Arial", size=24, weight="bold")
        self.button_font = font.Font(family="Arial", size=14, weight="bold")
        self.label_font = font.Font(family="Arial", size=12)
        self.score_font = font.Font(family="Arial", size=16, weight="bold")
        
        self.create_widgets()
    
    def create_widgets(self):
        # Title
        title_label = tk.Label(
            self.root,
            text="🎮 Rock Paper Scissor 🎮",
            font=self.title_font,
            bg="#2C3E50",
            fg="#ECF0F1"
        )
        title_label.pack(pady=20)
        
        # Score frame
        score_frame = tk.Frame(self.root, bg="#34495E")
        score_frame.pack(pady=10, padx=20, fill="x")
        
        self.player_score_label = tk.Label(
            score_frame,
            text=f"Player: {self.player_score}",
            font=self.score_font,
            bg="#34495E",
            fg="#3498DB"
        )
        self.player_score_label.pack(side="left", padx=20, pady=10)
        
        self.computer_score_label = tk.Label(
            score_frame,
            text=f"Computer: {self.computer_score}",
            font=self.score_font,
            bg="#34495E",
            fg="#E74C3C"
        )
        self.computer_score_label.pack(side="right", padx=20, pady=10)
        
        # Result display frame
        result_frame = tk.Frame(self.root, bg="#2C3E50")
        result_frame.pack(pady=20)
        
        self.player_choice_label = tk.Label(
            result_frame,
            text="Your Choice: -",
            font=self.label_font,
            bg="#2C3E50",
            fg="#ECF0F1"
        )
        self.player_choice_label.pack(pady=5)
        
        self.computer_choice_label = tk.Label(
            result_frame,
            text="Computer Choice: -",
            font=self.label_font,
            bg="#2C3E50",
            fg="#ECF0F1"
        )
        self.computer_choice_label.pack(pady=5)
        
        self.result_label = tk.Label(
            result_frame,
            text="Make your choice!",
            font=self.score_font,
            bg="#2C3E50",
            fg="#F39C12",
            wraplength=400
        )
        self.result_label.pack(pady=15)
        
        # Buttons frame
        buttons_frame = tk.Frame(self.root, bg="#2C3E50")
        buttons_frame.pack(pady=20)
        
        # Rock button
        rock_button = tk.Button(
            buttons_frame,
            text="🪨 Rock",
            font=self.button_font,
            bg="#95A5A6",
            fg="white",
            width=12,
            height=2,
            command=lambda: self.play("Rock")
        )
        rock_button.grid(row=0, column=0, padx=10, pady=10)
        
        # Paper button
        paper_button = tk.Button(
            buttons_frame,
            text="📄 Paper",
            font=self.button_font,
            bg="#3498DB",
            fg="white",
            width=12,
            height=2,
            command=lambda: self.play("Paper")
        )
        paper_button.grid(row=0, column=1, padx=10, pady=10)
        
        # Scissor button
        scissor_button = tk.Button(
            buttons_frame,
            text="✂️ Scissor",
            font=self.button_font,
            bg="#E74C3C",
            fg="white",
            width=12,
            height=2,
            command=lambda: self.play("Scissor")
        )
        scissor_button.grid(row=0, column=2, padx=10, pady=10)
        
        # Reset button
        reset_button = tk.Button(
            self.root,
            text="Reset Game",
            font=self.button_font,
            bg="#16A085",
            fg="white",
            width=20,
            height=1,
            command=self.reset_game
        )
        reset_button.pack(pady=20)
    
    def play(self, player_choice):
        # Computer makes random choice
        computer_choice = random.choice(self.choices)
        
        # Update choice labels
        self.player_choice_label.config(text=f"Your Choice: {player_choice}")
        self.computer_choice_label.config(text=f"Computer Choice: {computer_choice}")
        
        # Determine winner
        result = self.determine_winner(player_choice, computer_choice)
        
        # Update result label
        if result == "win":
            self.player_score += 1
            self.result_label.config(text="🎉 You Win! 🎉", fg="#2ECC71")
        elif result == "lose":
            self.computer_score += 1
            self.result_label.config(text="😢 You Lose! 😢", fg="#E74C3C")
        else:
            self.result_label.config(text="🤝 It's a Tie! 🤝", fg="#F39C12")
        
        # Update scores
        self.update_scores()
    
    def determine_winner(self, player, computer):
        if player == computer:
            return "tie"
        
        # Define winning conditions
        winning_conditions = {
            "Rock": "Scissor",
            "Paper": "Rock",
            "Scissor": "Paper"
        }
        
        if winning_conditions[player] == computer:
            return "win"
        else:
            return "lose"
    
    def update_scores(self):
        self.player_score_label.config(text=f"Player: {self.player_score}")
        self.computer_score_label.config(text=f"Computer: {self.computer_score}")
    
    def reset_game(self):
        self.player_score = 0
        self.computer_score = 0
        self.player_choice_label.config(text="Your Choice: -")
        self.computer_choice_label.config(text="Computer Choice: -")
        self.result_label.config(text="Make your choice!", fg="#F39C12")
        self.update_scores()

# Create and run the game
if __name__ == "__main__":
    root = tk.Tk()
    game = RockPaperScissorGame(root)
    root.mainloop()