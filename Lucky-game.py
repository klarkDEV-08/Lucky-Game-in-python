import tkinter as tk
from tkinter import messagebox
import random

def game_function():
    try:
        user_input = int(entry_size.get())

        
        if user_input < 0 or user_input > 5:
            messagebox.showerror("Erro", "Você deve escolher um número de 0 a 5!")
            return
        
        
        number = [0, 1, 2, 3, 4, 5]
        number_list_random = random.choice(number)

        result_var.set(number_list_random)

        
        if user_input == number_list_random:
            messagebox.showinfo("Resultado", "Parabéns! Você acertou!")
        else: 
            messagebox.showinfo("Resultado", "Que pena, tente novamente!")
        
    except ValueError:
        messagebox.showerror("Erro", "Por favor, insira um número válido")


janela = tk.Tk()
janela.title("Lucky-Game")
janela.geometry("450x350")
janela.config(padx=20, pady=20)

result_var = tk.StringVar()


label_instrucao = tk.Label(janela, text="Adivinhe um número de 0 a 5:", font=("Arial", 12), justify="center")
label_instrucao.pack(pady=5)

entry_size = tk.Entry(janela, font=("Arial", 12), width=10, justify="center")
entry_size.insert(0, "3") 
entry_size.pack(pady=5)

button_go = tk.Button(janela, text="Adivinhar", command=game_function,
                      font=("Arial", 12, "bold"), bg="#4CAF50", fg="white", cursor="hand2")
button_go.pack(pady=15)

entry_results = tk.Entry(janela, textvariable=result_var, font=("Courier", 14),
                         width=25, justify="center", state="readonly")
entry_results.pack(pady=5)

janela.mainloop()
