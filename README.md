# 🎲 Dice Roller

A simple command-line Dice Roller application written in Python.

The program allows users to roll different types of dice, roll multiple dice at once, view statistics, and keep track of previous rolls during the current session.

## ✨ Features

* Roll different types of dice: **D4, D6, D8, D10, D12, D20, and D100**
* Roll multiple dice at once
* Quick D20 roll
* Display individual roll results
* Calculate the total value of rolled dice
* Show the highest and lowest roll
* Calculate the average roll
* Detect a **Natural 20** and **Critical Fail** when rolling a D20
* View roll history
* Clear roll history
* View statistics from the current session
* Input validation for incorrect values
* Interactive command-line menu

## 🛠️ Technologies

* Python 3
* Python `random` module

No external libraries are required.

## 🚀 How to Run

1. Make sure Python 3 is installed on your computer.

2. Clone the repository:

```bash
git clone https://github.com/nhypen/dice-roller-python.git
```

3. Open the project directory:

```bash
cd dice-roller-python
```

4. Run the program:

```bash
python dice_roller.py
```

Depending on your system, you may need to use:

```bash
python3 dice_roller.py
```

## 🎮 How to Use

After starting the program, you will see the main menu:

```text
=============================================
🎲 DICE ROLLER 🎲
=============================================

Choose an option:
1. Roll dice
2. Quick roll D20
3. Show roll history
4. Clear roll history
5. Show statistics
0. Exit
```

Choose an option by entering its number.

### Rolling Dice

Select option `1` to choose a dice type and the number of dice you want to roll.

Example:

```text
Available dice:
D4  D6  D8  D10  D12  D20  D100

Choose dice type: D6
How many dice do you want to roll? 3

🎲 Rolling 3 × D6

Results: 5, 2, 6
➕ Total:   13
⬆ Highest: 6
⬇ Lowest:  2
📊 Average: 4.33
```

### Quick D20

Option `2` instantly rolls one D20.

Rolling a `20` displays:

```text
🔥 NATURAL 20!
```

Rolling a `1` displays:

```text
💀 CRITICAL FAIL!
```

### Roll History

Option `3` displays all rolls made during the current session.

Example:

```text
1. 3 × D6 → [5, 2, 6] Total: 13
2. 1 × D20 → [17] Total: 17
3. 2 × D8 → [4, 7] Total: 11
```

### Statistics

Option `5` displays statistics for all dice rolled during the current session, including:

* Number of roll actions
* Total number of dice rolled
* Total value of all rolls
* Highest roll
* Lowest roll
* Average roll

## 📚 What This Project Demonstrates

This project demonstrates basic Python programming concepts, including:

* Functions
* Loops
* Conditional statements
* Lists
* Dictionaries
* User input
* Input validation
* Exception handling
* Random number generation
* Basic calculations
* Working with stored data during a program session

## Author
nhypen
