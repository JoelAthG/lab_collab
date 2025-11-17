"""
Simple COVID-19 Expert System (Pure Python, Tkinter)
- No clipspy required
- Single file
- 2 rules:
    1) COVID-19 suspected if Fever + Cough + Loss of Smell
    2) Influenza/Common Cold if Fever + Cough but no Loss of Smell
"""

import tkinter as tk
from tkinter import messagebox

# --- Expert System Rules ---
def diagnose_symptoms(symptoms):
    """
    symptoms: list of selected symptom strings
    returns: list of diagnosis results
    """
    results = []

    # Rule 1: COVID-19
    if all(symptom in symptoms for symptom in ["fever", "cough", "loss_of_smell"]):
        results.append("COVID-19 Suspected")

    # Rule 2: Influenza/Common Cold
    elif all(symptom in symptoms for symptom in ["fever", "cough"]) and "loss_of_smell" not in symptoms:
        results.append("Influenza or Common Cold")

    return results

# --- Tkinter UI ---
class CovidExpertApp:
    def __init__(self, root):
        self.root = root
        root.title("COVID-19 Expert System")
        self.build_ui()

    def build_ui(self):
        frm = tk.Frame(self.root, padx=12, pady=12)
        frm.pack()

        tk.Label(frm, text="Select symptoms you have:").grid(row=0, column=0, sticky="w")

        # symptom checkboxes
        self.symptoms_vars = {
            "fever": tk.IntVar(),
            "cough": tk.IntVar(),
            "loss_of_smell": tk.IntVar(),
            "sore_throat": tk.IntVar(),
            "headache": tk.IntVar(),
        }

        row = 1
        for name, var in self.symptoms_vars.items():
            pretty = name.replace("_", " ").title()
            cb = tk.Checkbutton(frm, text=pretty, variable=var)
            cb.grid(row=row, column=0, sticky="w")
            row += 1

        btn = tk.Button(frm, text="Diagnose", command=self.diagnose)
        btn.grid(row=row, column=0, pady=(8, 0), sticky="w")

        self.result_label = tk.Label(frm, text="", font=("Helvetica", 12), wraplength=380, justify="left")
        self.result_label.grid(row=row+1, column=0, pady=(10,0))

        tk.Label(frm, text="(This is a demo; not medical advice.)", fg="gray").grid(row=row+2, column=0, sticky="w")

    def diagnose(self):
        selected = [name for name, var in self.symptoms_vars.items() if var.get() == 1]
        results = diagnose_symptoms(selected)

        if results:
            result_text = "Diagnosis result(s):\n- " + "\n- ".join(results)
        else:
            result_text = "No diagnosis could be inferred. Try selecting other symptoms."

        self.result_label.config(text=result_text)

# --- Run the App ---
if __name__ == "__main__":
    root = tk.Tk()
    app = CovidExpertApp(root)
    root.mainloop()
