import tkinter as tk 
window=tk.Tk()
window.geometry("400x400")
frame1=tk.Frame(window,bg="lightblue")
frame1.pack(expand=True,fill="both")
frame2=tk.Frame(window,bg="lightgreen")
frame3=tk.Frame(window,bg="orange")

lab1=tk.Label(frame2,text="Bonsoir")
lab1.pack(anchor="w")
rep=tk.IntVar(value=-1)
questions = [
{"question": "Qui a créé Python ?",
"options": ["Guido van Rossum", "James Gosling", "Bjarne Stroustrup", "Dennis Ritchie"],
"correct": 0},
{"question": "Quelle est l’extension des fichiers Python ?",
"options": [".java", ".cpp", ".py", ".js"],
"correct": 2}
]


score=0
tk.Label(frame2,text="===Bienvenue au quiz python===\n").pack(anchor="w")

# Parcours des questions
#for i, q in enumerate(questions, start=1):
current_question=0
def load_question():
   
    if current_question<len(questions):


        q1=questions[current_question]
        
        tk.Label(frame2,text=f"Question {current_question}: {q1['question']}").pack(anchor="w")
            # Affiche les options
        for j, option in enumerate(q1["options"]):
            tk.Radiobutton(frame2,text=f"{j}. {option}", variable=rep, value=j).pack(anchor="w")
        print(rep.get())
    


q1=questions[current_question]
def valider():
    global current_question
    #
    
    if rep.get()==q1["correct"]:
       lab2=tk.Label(frame2, text ="La reponse est correcte")
       lab2.pack(anchor="w")
       global score
       score+=1
    else:
       lab3=tk.Label(frame2, text ="La reponse est incorrecte")
       lab3.pack(anchor="w")

btnVal=tk.Button(frame2,text="Valider", command=valider)
btnVal.pack(anchor="w")


def suivant():
    #print(current_question)
    global current_question
    current_question+=1

    if current_question<len(questions):
        load_question()
    else:
        frame2.pack_forget()
        frame3.pack(expand=True,fill="both")
        tk.Label(frame3,text="Résultats\nScore = ").pack(anchor="w")

btnSvt=tk.Button(frame2,text="Suivant", command=suivant)
btnSvt.pack(anchor="w")
    


start=tk.Label(frame1,text="Page de démarrage")
start.pack()
def demarrer():
    frame1.pack_forget()
    frame2.pack(expand=True,fill="both")
    load_question()
    
btStart=tk.Button(frame1,text="Demarrer", command=demarrer)
btStart.pack()
window.mainloop()