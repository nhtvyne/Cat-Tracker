# -*- coding: utf-8 -*-
"""
Created on Mon Nov 30 20:52:30 2026

@author: thaor
"""

import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd

# ---------------- DATA ----------------
# Sample data only. Replace with real nutrition label info, or load a CSV
# with pd.read_csv("cat_foods.csv").
FOODS = pd.DataFrame([
    {"name": "Sample Chicken Dry", "kcal_per_cup": 380, "protein_pct": 36, "fat_pct": 18,
     "ingredients": "chicken, brown rice, chicken fat, peas, salmon oil"},
    {"name": "Sample Salmon Dry", "kcal_per_cup": 410, "protein_pct": 34, "fat_pct": 20,
     "ingredients": "salmon, oatmeal, pea protein, flaxseed, fish oil"},
    {"name": "Sample Turkey Wet", "kcal_per_cup": 300, "protein_pct": 40, "fat_pct": 12,
     "ingredients": "turkey, water, turkey liver, carrots, garlic, taurine"},
    {"name": "Sample Beef Stew Wet", "kcal_per_cup": 260, "protein_pct": 38, "fat_pct": 10,
     "ingredients": "beef, beef broth, potatoes, onion, chicken liver"},
])

# Ingredients that are toxic to cats (all members of the Allium family, plus a few others)
HARMFUL = ["onion", "garlic", "chive", "leek"]

# Multipliers applied to Resting Energy Requirement (RER)
ACTIVITY_FACTORS = {
    "Kitten (under 4 months)": 2.5,
    "Indoor, neutered": 1.2,
    "Indoor, intact": 1.4,
    "Outdoor / very active": 1.6,
    "Weight loss": 0.8,
}

# Breed tendencies for the fun MBTI test.
# Each axis: positive favors the FIRST letter (E, S, T, J), negative favors the second.
BREED_SCORES = {
    "Siamese":           {"EI": 2,  "SN": -1, "TF": 0,  "JP": -1},
    "Maine Coon":        {"EI": -1, "SN": 1,  "TF": 0,  "JP": 1},
    "Persian":           {"EI": -2, "SN": 1,  "TF": -1, "JP": 2},
    "Bengal":            {"EI": 2,  "SN": -2, "TF": -1, "JP": -1},
    "Ragdoll":           {"EI": -1, "SN": 0,  "TF": -2, "JP": 1},
    "British Shorthair": {"EI": -1, "SN": 1,  "TF": 1,  "JP": 2},
    "Sphynx":            {"EI": 2,  "SN": -1, "TF": -1, "JP": -2},
    "Domestic Shorthair": {"EI": 0, "SN": 0,  "TF": 0,  "JP": 0},
}

TRAIT_NAMES = {
    "E": "Social butterfly", "I": "Quiet observer",
    "S": "Routine lover", "N": "Curious explorer",
    "T": "Independent thinker", "F": "Affectionate cuddler",
    "J": "Schedule keeper", "P": "Go-with-the-flow",
}


# ---------------- LOGIC ----------------
def resting_energy(weight_kg):
    """Resting Energy Requirement: RER = 70 * weight^0.75"""
    return 70 * weight_kg ** 0.75


def daily_calories(weight_kg, activity):
    return resting_energy(weight_kg) * ACTIVITY_FACTORS[activity]


def find_harmful(ingredients):
    text = ingredients.lower()
    return [word for word in HARMFUL if word in text]


def cat_mbti(breed, weight_kg, age_years):
    scores = {"EI": 0, "SN": 0, "TF": 0, "JP": 0}
    for axis, value in BREED_SCORES.get(breed, {}).items():
        scores[axis] += value

    # Size adjustments
    if weight_kg < 3.5:          # small and quick
        scores["EI"] += 1
    elif weight_kg > 6:          # large and laid-back
        scores["EI"] -= 1
        scores["JP"] += 1

    # Age adjustments
    if age_years < 1:            # playful kitten
        scores["EI"] += 1
    elif age_years >= 10:        # settled senior
        scores["JP"] += 1

    letters = ""
    for axis in ["EI", "SN", "TF", "JP"]:
        letters += axis[0] if scores[axis] >= 0 else axis[1]
    return letters


def parse_positive_float(text, label):
    try:
        value = float(text)
        if value <= 0:
            raise ValueError
        return value
    except ValueError:
        messagebox.showerror("Invalid input", f"Please enter a valid {label}.")
        return None


# ---------------- GUI ----------------
class PawCheckApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("PawCheck")
        self.geometry("600x480")

        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)

        for title, builder in [
            ("Food Checker", self.build_checker),
            ("Compare Foods", self.build_compare),
            ("Calorie Calculator", self.build_calculator),
            ("Cat MBTI", self.build_mbti),
        ]:
            frame = ttk.Frame(notebook, padding=15)
            notebook.add(frame, text=title)
            builder(frame)

    # ----- Tab 1: Food Checker -----
    def build_checker(self, frame):
        ttk.Label(frame, text="Choose a cat food:").pack(anchor="w")
        self.food_var = tk.StringVar()
        ttk.Combobox(frame, textvariable=self.food_var, state="readonly",
                     values=list(FOODS["name"]), width=40).pack(anchor="w", pady=5)
        ttk.Button(frame, text="Check Food", command=self.check_food).pack(anchor="w")
        self.checker_result = ttk.Label(frame, text="", justify="left", wraplength=540)
        self.checker_result.pack(anchor="w", pady=10)

    def check_food(self):
        row_df = FOODS[FOODS["name"] == self.food_var.get()]
        if row_df.empty:
            messagebox.showwarning("No selection", "Please choose a food first.")
            return
        row = row_df.iloc[0]
        text = (f"{row['name']}\n"
                f"Calories: {row['kcal_per_cup']} kcal per cup\n"
                f"Protein: {row['protein_pct']}%    Fat: {row['fat_pct']}%\n"
                f"Ingredients: {row['ingredients']}\n\n")
        found = find_harmful(row["ingredients"])
        if found:
            text += "WARNING: contains " + ", ".join(found) + ", which is toxic to cats."
        else:
            text += "No listed harmful ingredients found."
        self.checker_result.config(text=text)

    # ----- Tab 2: Compare -----
    def build_compare(self, frame):
        names = list(FOODS["name"])
        self.cmp_a = tk.StringVar()
        self.cmp_b = tk.StringVar()

        row = ttk.Frame(frame)
        row.pack(anchor="w")
        ttk.Label(row, text="Food A:").grid(row=0, column=0, sticky="w")
        ttk.Combobox(row, textvariable=self.cmp_a, state="readonly",
                     values=names, width=24).grid(row=0, column=1, padx=5)
        ttk.Label(row, text="Food B:").grid(row=1, column=0, sticky="w", pady=5)
        ttk.Combobox(row, textvariable=self.cmp_b, state="readonly",
                     values=names, width=24).grid(row=1, column=1, padx=5, pady=5)

        ttk.Button(frame, text="Compare", command=self.compare_foods).pack(anchor="w")
        self.compare_result = ttk.Label(frame, text="", justify="left", wraplength=540)
        self.compare_result.pack(anchor="w", pady=10)

    def compare_foods(self):
        a_df = FOODS[FOODS["name"] == self.cmp_a.get()]
        b_df = FOODS[FOODS["name"] == self.cmp_b.get()]
        if a_df.empty or b_df.empty:
            messagebox.showwarning("Missing selection", "Please choose two foods.")
            return
        a, b = a_df.iloc[0], b_df.iloc[0]

        a_ings = {i.strip() for i in a["ingredients"].split(",")}
        b_ings = {i.strip() for i in b["ingredients"].split(",")}

        text = (f"{'':22}{a['name']:<24}{b['name']}\n"
                f"{'Calories (kcal/cup)':<22}{str(a['kcal_per_cup']):<24}{b['kcal_per_cup']}\n"
                f"{'Protein (%)':<22}{str(a['protein_pct']):<24}{b['protein_pct']}\n"
                f"{'Fat (%)':<22}{str(a['fat_pct']):<24}{b['fat_pct']}\n\n"
                f"Only in {a['name']}: {', '.join(sorted(a_ings - b_ings)) or 'none'}\n"
                f"Only in {b['name']}: {', '.join(sorted(b_ings - a_ings)) or 'none'}\n"
                f"Shared: {', '.join(sorted(a_ings & b_ings)) or 'none'}")
        self.compare_result.config(text=text)

    # ----- Tab 3: Calorie Calculator -----
    def build_calculator(self, frame):
        ttk.Label(frame, text="Cat's weight (kg):").pack(anchor="w")
        self.calc_weight = tk.StringVar()
        ttk.Entry(frame, textvariable=self.calc_weight, width=15).pack(anchor="w", pady=3)

        ttk.Label(frame, text="Activity / life stage:").pack(anchor="w", pady=(8, 0))
        self.calc_activity = tk.StringVar(value="Indoor, neutered")
        ttk.Combobox(frame, textvariable=self.calc_activity, state="readonly",
                     values=list(ACTIVITY_FACTORS), width=30).pack(anchor="w", pady=3)

        ttk.Button(frame, text="Calculate", command=self.calculate).pack(anchor="w", pady=8)
        self.calc_result = ttk.Label(frame, text="", justify="left", wraplength=540)
        self.calc_result.pack(anchor="w")

    def calculate(self):
        weight = parse_positive_float(self.calc_weight.get(), "weight")
        if weight is None:
            return
        activity = self.calc_activity.get()
        rer = resting_energy(weight)
        der = daily_calories(weight, activity)
        self.calc_result.config(
            text=f"Resting Energy Requirement (RER): {rer:.0f} kcal/day\n"
                 f"Estimated daily calories ({activity}): {der:.0f} kcal/day\n\n"
                 "This is a rough estimate. Ask your vet for a personalized plan.")

    # ----- Tab 4: Cat MBTI -----
    def build_mbti(self, frame):
        ttk.Label(frame, text="Breed:").pack(anchor="w")
        self.mbti_breed = tk.StringVar(value="Domestic Shorthair")
        ttk.Combobox(frame, textvariable=self.mbti_breed, state="readonly",
                     values=list(BREED_SCORES), width=30).pack(anchor="w", pady=3)

        ttk.Label(frame, text="Weight (kg):").pack(anchor="w", pady=(8, 0))
        self.mbti_weight = tk.StringVar()
        ttk.Entry(frame, textvariable=self.mbti_weight, width=15).pack(anchor="w", pady=3)

        ttk.Label(frame, text="Age (years):").pack(anchor="w", pady=(8, 0))
        self.mbti_age = tk.StringVar()
        ttk.Entry(frame, textvariable=self.mbti_age, width=15).pack(anchor="w", pady=3)

        ttk.Button(frame, text="Find My Cat's Type", command=self.run_mbti).pack(anchor="w", pady=8)
        self.mbti_result = ttk.Label(frame, text="", justify="left", wraplength=540)
        self.mbti_result.pack(anchor="w")

    def run_mbti(self):
        weight = parse_positive_float(self.mbti_weight.get(), "weight")
        age = parse_positive_float(self.mbti_age.get(), "age")
        if weight is None or age is None:
            return
        mbti_type = cat_mbti(self.mbti_breed.get(), weight, age)
        lines = [f"{letter}: {TRAIT_NAMES[letter]}" for letter in mbti_type]
        self.mbti_result.config(
            text=f"Your cat's type: {mbti_type}\n" + "\n".join(lines) +
                 "\n\nFor fun only. This is not a scientific personality test.")


if __name__ == "__main__":
    PawCheckApp().mainloop()