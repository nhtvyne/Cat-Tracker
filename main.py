#Vy Nguyen 
#CIS1051 Section 2
#Final Project

import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd

# ---------- 1. Load the food data from the CSV file ----------
# cat_foods.csv must be in the same folder as this program.
foods = pd.read_csv("cat_foods.csv")
foods["ingredients"] = foods["ingredients"].fillna("")   # blank ingredient lists become ""
food_names = list(foods["name"])

# ---------- 2. Settings ----------
TOXIC_INGREDIENTS = ["onion", "garlic", "chive", "leek"]

ACTIVITY_LEVELS = {
    "Indoor, neutered": 1.2,
    "Indoor, not neutered": 1.4,
    "Outdoor / very active": 1.6,
    "Weight loss": 0.8,
}

# A starting personality type for each breed (fun, not scientific)
BREED_TYPES = {
    "Siamese": "ENFP",
    "Maine Coon": "ISTJ",
    "Persian": "ISFJ",
    "Bengal": "ESTP",
    "Ragdoll": "INFP",
    "British Shorthair": "INTJ",
    "Sphynx": "ESFP",
    "Domestic Shorthair": "ISFP",
}

TRAIT_NAMES = {
    "E": "Social butterfly", "I": "Quiet observer",
    "S": "Routine lover", "N": "Curious explorer",
    "T": "Independent thinker", "F": "Affectionate cuddler",
    "J": "Schedule keeper", "P": "Go-with-the-flow",
}


# ---------- 3. Helper functions ----------
def show_value(value, unit):
    """Return the value with its unit, or 'not on file' if the CSV has no value."""
    if pd.isna(value):
        return "not on file"
    if isinstance(value, float) and value.is_integer():
        value = int(value)          # show 3740 instead of 3740.0
    return f"{value}{unit}"


def get_food(name):
    """Return the row of the food table that has this name."""
    return foods[foods["name"] == name].iloc[0]


def find_toxic(ingredients):
    """Return a list of toxic words found in the ingredient text."""
    found = []
    text = ingredients.lower()
    for word in TOXIC_INGREDIENTS:
        if word in text:
            found.append(word)
    return found


def calculate_calories(weight, activity):
    """Return (RER, daily calories). RER = 70 x weight^0.75."""
    rer = 70 * (weight ** 0.75)
    daily = rer * ACTIVITY_LEVELS[activity]
    return rer, daily


def make_cat_type(breed, weight, age):
    """Start with the breed's type, then change a letter for size or age."""
    cat_type = BREED_TYPES[breed]
    if weight < 3.5 or age < 1:
        cat_type = "E" + cat_type[1:]      # small or young cats are social
    if age >= 10:
        cat_type = cat_type[:3] + "J"      # older cats like a routine
    return cat_type


# ---------- 4. Button functions ----------
def check_food():
    row = get_food(food_choice.get())

    text = (
        f"{row['name']} ({row['brand']}, {row['type']})\n\n"
        f"Calories per kg: {show_value(row['kcal_per_kg'], ' kcal')}\n"
        f"Calories per cup: {show_value(row['kcal_per_cup'], ' kcal')}\n"
        f"Calories per can: {show_value(row['kcal_per_can'], ' kcal')}\n"
        f"Protein (minimum): {show_value(row['protein_min_pct'], '%')}\n"
        f"Fat (minimum): {show_value(row['fat_min_pct'], '%')}\n"
        f"Fiber: {show_value(row['fiber_pct'], '%')}\n\n"
    )

    if row["ingredients"] == "":
        text += "No ingredient list on file, so the toxic-ingredient check could not run."
    else:
        found = find_toxic(row["ingredients"])
        if len(found) > 0:
            text += "WARNING: this food contains " + ", ".join(found) + ", which is toxic to cats."
        else:
            text += "No toxic ingredients from our list were found."

    checker_result.config(text=text)


def compare_foods():
    a = get_food(compare_a.get())
    b = get_food(compare_b.get())

    # Turn each ingredient list into a Python list of ingredient names
    a_list = [item.strip() for item in a["ingredients"].split(",") if item.strip() != ""]
    b_list = [item.strip() for item in b["ingredients"].split(",") if item.strip() != ""]

    only_a = [item for item in a_list if item not in b_list]
    only_b = [item for item in b_list if item not in a_list]

    text = (
        f"Calories per kg:  {a['name']}: {show_value(a['kcal_per_kg'], '')}   |   "
        f"{b['name']}: {show_value(b['kcal_per_kg'], '')}\n"
        f"Protein (minimum):  {show_value(a['protein_min_pct'], '%')}   |   "
        f"{show_value(b['protein_min_pct'], '%')}\n"
        f"Fat (minimum):  {show_value(a['fat_min_pct'], '%')}   |   "
        f"{show_value(b['fat_min_pct'], '%')}\n\n"
    )

    if len(a_list) == 0 or len(b_list) == 0:
        text += "One or both ingredient lists are not on file, so they cannot be compared."
    else:
        text += f"Only in {a['name']}:\n{', '.join(only_a) or 'nothing'}\n\n"
        text += f"Only in {b['name']}:\n{', '.join(only_b) or 'nothing'}"

    compare_result.config(text=text)


def calculate_button_clicked():
    try:
        weight = float(weight_entry.get())
    except ValueError:
        messagebox.showerror("Invalid weight", "Please type your cat's weight as a number, such as 4.5")
        return

    if weight <= 0:
        messagebox.showerror("Invalid weight", "The weight must be more than 0.")
        return

    rer, daily = calculate_calories(weight, activity_choice.get())
    calorie_result.config(
        text=f"Resting energy (RER): {rer:.0f} calories per day\n"
             f"Estimated daily calories: {daily:.0f} calories per day\n\n"
             "This is a rough estimate. Ask your vet for a plan made for your cat."
    )


def mbti_button_clicked():
    try:
        weight = float(mbti_weight_entry.get())
        age = float(mbti_age_entry.get())
    except ValueError:
        messagebox.showerror("Invalid input", "Please type the weight and age as numbers.")
        return

    cat_type = make_cat_type(breed_choice.get(), weight, age)
    lines = [f"{letter}: {TRAIT_NAMES[letter]}" for letter in cat_type]
    mbti_result.config(
        text=f"Your cat's type: {cat_type}\n" + "\n".join(lines) +
             "\n\nFor fun only. This is not a scientific personality test."
    )


# ---------- 5. Build the window ----------
window = tk.Tk()
window.title("PawCheck")
window.geometry("640x560")

notebook = ttk.Notebook(window)
notebook.pack(fill="both", expand=True, padx=10, pady=10)

# --- Tab 1: Food Checker ---
checker_tab = ttk.Frame(notebook, padding=15)
notebook.add(checker_tab, text="Food Checker")

ttk.Label(checker_tab, text="Choose a cat food:").pack(anchor="w")
food_choice = tk.StringVar(value=food_names[0])
ttk.Combobox(checker_tab, textvariable=food_choice, values=food_names,
             state="readonly", width=70).pack(anchor="w", pady=5)
ttk.Button(checker_tab, text="Check This Food", command=check_food).pack(anchor="w")
checker_result = ttk.Label(checker_tab, text="", justify="left", wraplength=580)
checker_result.pack(anchor="w", pady=10)

# --- Tab 2: Compare Foods ---
compare_tab = ttk.Frame(notebook, padding=15)
notebook.add(compare_tab, text="Compare Foods")

ttk.Label(compare_tab, text="First food:").pack(anchor="w")
compare_a = tk.StringVar(value=food_names[0])
ttk.Combobox(compare_tab, textvariable=compare_a, values=food_names,
             state="readonly", width=70).pack(anchor="w", pady=3)

ttk.Label(compare_tab, text="Second food:").pack(anchor="w", pady=(8, 0))
compare_b = tk.StringVar(value=food_names[1])
ttk.Combobox(compare_tab, textvariable=compare_b, values=food_names,
             state="readonly", width=70).pack(anchor="w", pady=3)

ttk.Button(compare_tab, text="Compare", command=compare_foods).pack(anchor="w", pady=8)
compare_result = ttk.Label(compare_tab, text="", justify="left", wraplength=580)
compare_result.pack(anchor="w", pady=5)

# --- Tab 3: Calorie Calculator ---
calc_tab = ttk.Frame(notebook, padding=15)
notebook.add(calc_tab, text="Calorie Calculator")

ttk.Label(calc_tab, text="Cat's weight in kg:").pack(anchor="w")
weight_entry = ttk.Entry(calc_tab, width=15)
weight_entry.pack(anchor="w", pady=3)

ttk.Label(calc_tab, text="Activity level:").pack(anchor="w", pady=(8, 0))
activity_choice = tk.StringVar(value="Indoor, neutered")
ttk.Combobox(calc_tab, textvariable=activity_choice, values=list(ACTIVITY_LEVELS),
             state="readonly", width=30).pack(anchor="w", pady=3)

ttk.Button(calc_tab, text="Calculate", command=calculate_button_clicked).pack(anchor="w", pady=8)
calorie_result = ttk.Label(calc_tab, text="", justify="left", wraplength=580)
calorie_result.pack(anchor="w")

# --- Tab 4: Cat Personality (MBTI) ---
mbti_tab = ttk.Frame(notebook, padding=15)
notebook.add(mbti_tab, text="Cat Personality")

ttk.Label(mbti_tab, text="Breed:").pack(anchor="w")
breed_choice = tk.StringVar(value="Domestic Shorthair")
ttk.Combobox(mbti_tab, textvariable=breed_choice, values=list(BREED_TYPES),
             state="readonly", width=30).pack(anchor="w", pady=3)

ttk.Label(mbti_tab, text="Weight in kg:").pack(anchor="w", pady=(8, 0))
mbti_weight_entry = ttk.Entry(mbti_tab, width=15)
mbti_weight_entry.pack(anchor="w", pady=3)

ttk.Label(mbti_tab, text="Age in years:").pack(anchor="w", pady=(8, 0))
mbti_age_entry = ttk.Entry(mbti_tab, width=15)
mbti_age_entry.pack(anchor="w", pady=3)

ttk.Button(mbti_tab, text="Find My Cat's Type", command=mbti_button_clicked).pack(anchor="w", pady=8)
mbti_result = ttk.Label(mbti_tab, text="", justify="left", wraplength=580)
mbti_result.pack(anchor="w")

window.mainloop()
