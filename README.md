
# ✊ ✋ ✌️ Rock, Paper, Scissors — Python & Streamlit

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit&logoColor=white)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)

An interactive Rock, Paper, Scissors game implemented in Python using two different programming approaches: **procedural programming** and **object-oriented programming (OOP)**.

The project also includes a Streamlit dashboard that provides a graphical interface while reusing the existing procedural game logic.

The main purpose of this project is to explore different programming paradigms, modular software design, code reusability, and interactive application development.

Future extensions will focus on probability, statistical analysis, and adaptive computer strategies.

---

## 📑 Table of Contents

- [Project Objectives](#-project-objectives)
- [Features](#-features)
- [Game Rules](#-game-rules)
- [Programming Approaches](#-programming-approaches)
- [Project Architecture](#-project-architecture)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Running the Application](#-running-the-application)
- [Interactive Dashboard](#-interactive-dashboard)
- [Technologies and Concepts](#-technologies-and-concepts)
- [Current Limitations](#-current-limitations)
- [Future Development](#-future-development)
- [Author](#-author)

---

## 🎯 Project Objectives

The objectives of this project are to:

- Implement the same problem using two different programming paradigms.
- Understand the differences between procedural and object-oriented programming.
- Develop modular and reusable Python code.
- Separate game logic from the user interface.
- Practice type annotations, docstrings, and code documentation.
- Develop an interactive web application using Streamlit.
- Establish a foundation for future statistical analysis and predictive modeling.

---

## ✨ Features

### Core Game

- Player versus computer gameplay.
- Randomly generated computer choices.
- Automatic winner determination.
- Multiple rounds in the command-line implementations.
- Input validation for recognized game choices.

### Programming Implementations

- Procedural implementation using independent functions.
- Object-oriented implementation using classes and methods.
- Documented functions and methods.
- Python type annotations.

### Streamlit Dashboard

- Interactive player selection.
- Emoji-based game choices.
- Responsive two-column result layout.
- Visual feedback for wins, losses, and ties.
- Reusable game logic imported from the procedural implementation.

---

## 🎮 Game Rules

Both the player and the computer select one of three possible moves:

- ✊ Rock
- ✋ Paper
- ✌️ Scissors

The winner is determined according to the following rules:

| Player / Computer | ✊ Rock | ✋ Paper | ✌️ Scissors |
|---|---|---|---|
| ✊ Rock | Tie | Loss | Win |
| ✋ Paper | Win | Tie | Loss |
| ✌️ Scissors | Loss | Win | Tie |

- Rock beats scissors.
- Paper beats rock.
- Scissors beats paper.
- Identical choices result in a tie.

---

## 🧩 Programming Approaches

### 1. Procedural Programming

The procedural implementation organizes the game into independent functions.

**Source file:** `src/game_procedural.py`

The main functions are:

| Function | Description |
|---|---|
| `get_user_choice()` | Collects and validates the player's choice. |
| `get_computer_choice()` | Randomly generates the computer's choice. |
| `determine_winner()` | Determines the outcome of a round. |
| `play()` | Coordinates a complete command-line game round. |

This approach provides a straightforward structure and makes individual functions easy to reuse in other applications.

The Streamlit dashboard uses the following functions directly:

```python
from game_procedural import (
    get_computer_choice,
    determine_winner
)
```

### 2. Object-Oriented Programming

The object-oriented implementation encapsulates the game logic within a class.

**Source file:** `src/game_oop.py`

The main class is:

```python
class RockPaperScissors:
```

The class contains attributes and methods responsible for managing player information, available choices, and game execution.

| Method | Description |
|---|---|
| `__init__()` | Initializes the game object. |
| `get_player_choice()` | Collects and validates the player's choice. |
| `get_computer_choice()` | Generates a random computer choice. |
| `decide_winner()` | Determines the outcome of a round. |
| `play()` | Executes a complete game round. |

This approach provides a natural structure for future extensions involving player objects, score tracking, game history, and different computer strategies.

### Comparison of the Two Approaches

| Feature | Procedural | Object-Oriented |
|---|---|---|
| Code organization | Functions | Classes and methods |
| Data management | Local variables | Instance attributes |
| Encapsulation | Function-level | Class-level |
| Function reuse | Direct imports | Through object instances |
| State management | Explicit variables | Object attributes |
| Current dashboard integration | Implemented | Not implemented |
| Future extensions | Additional functions | Additional attributes, methods, and classes |

Both implementations solve the same problem while demonstrating different approaches to software organization.

---

## 🏗️ Project Architecture

The project follows the principle of **separation of concerns** by keeping the game logic independent of the graphical user interface.

```mermaid
flowchart TD
    A[Player] --> B[Streamlit Dashboard]
    B --> C[Player Choice]
    B --> D[get_computer_choice]
    C --> E[determine_winner]
    D --> E
    E --> F[Round Result]
    F --> G[Dashboard Visualization]
```

The Streamlit application is responsible for:

- Collecting the player's choice.
- Handling user interactions.
- Displaying the computer's choice.
- Presenting the outcome of each round.

The procedural module is responsible for:

- Generating random computer choices.
- Applying the game rules.
- Determining the winner.

This structure avoids duplicating the game logic and makes future development and testing easier.

---

## 📂 Project Structure

```text
rock-paper-scissors-python/
│
├── src/
│   ├── game_procedural.py
│   ├── game_oop.py
│   └── app.py
│
└── README.md
```

| File | Purpose |
|---|---|
| `game_procedural.py` | Function-based game implementation. |
| `game_oop.py` | Class-based game implementation. |
| `app.py` | Interactive Streamlit dashboard. |
| `README.md` | Project documentation. |

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/maryamakaberian/rock-paper-scissors-python.git
```

### 2. Navigate to the project directory

```bash
cd rock-paper-scissors-python
```

### 3. Create a virtual environment (optional)

```bash
python -m venv .venv
```

Activate the environment on Linux or macOS:

```bash
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install Streamlit

```bash
python -m pip install streamlit==1.50.0
```

The command-line implementations use only the Python standard library and do not require additional packages.

---

## 🚀 Running the Application

### Option 1: Procedural Version

```bash
python src/game_procedural.py
```

### Option 2: Object-Oriented Version

```bash
python src/game_oop.py
```

### Option 3: Interactive Streamlit Dashboard

```bash
python -m streamlit run src/app.py
```

The application should open automatically in your browser.

The default local address is:

```text
http://localhost:8501
```

---

## 🖥️ Interactive Dashboard

The Streamlit dashboard provides a graphical interface for playing against the computer.

### How to Play

1. Select Rock, Paper, or Scissors.
2. Click the **Play round** button.
3. View the computer's randomly generated choice.
4. Check the result of the round.
5. Play again by clicking the button.

The dashboard displays different visual messages depending on the outcome:

| Outcome | Visual Feedback |
|---|---|
| Player wins | 🏆 Green success message |
| Computer wins | 🤖 Red result message |
| Tie | 🤝 Informational message |

The interface uses emoji-based labels while preserving the original string values required by the game logic.

---

## 🛠️ Technologies and Concepts

### Technologies

| Technology | Application |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| `random` | Random computer choice generation |
| Git | Version control |
| GitHub | Repository hosting and documentation |

### Python Concepts

- Functions and return values
- Classes and objects
- Instance attributes and methods
- Dictionaries, lists, and tuples
- Conditional statements
- Loops and input validation
- Random number generation
- Lambda functions
- Type annotations
- Docstrings
- Module imports
- Modular programming

### Software Development Concepts

- Procedural programming
- Object-oriented programming
- Separation of concerns
- Code reusability
- Encapsulation
- Version control
- Interactive application development

---

## ⚠️ Current Limitations

The current implementation focuses on the core game mechanics and the graphical user interface.

- The computer selects its moves randomly.
- Scores are not yet stored between rounds.
- Game history is not yet recorded.
- Dashboard results are not persistent across widget-triggered reruns.
- Command-line input validation requires further improvement.
- Automated unit tests have not yet been implemented.

These limitations will be addressed in future development stages.

---

## 📈 Future Development

The long-term goal is to extend this project from a simple interactive game into a small experimental platform for statistical analysis and predictive modeling.

### Phase 1 — Core Implementation

- [x] Procedural game implementation
- [x] Object-oriented game implementation
- [x] Type annotations and docstrings
- [x] Interactive Streamlit dashboard
- [x] Emoji-based user interface
- [ ] Improved input validation
- [ ] Automated unit tests

### Phase 2 — Game Statistics

- [ ] Persistent score tracking using Streamlit session state
- [ ] Game history
- [ ] Player and computer win rates
- [ ] Choice frequency analysis
- [ ] Interactive statistical visualizations
- [ ] Export game history as a CSV file

### Phase 3 — Probability and Statistical Analysis

- [ ] Monte Carlo simulations
- [ ] Theoretical versus empirical winning probabilities
- [ ] Analysis of player choice distributions
- [ ] Statistical tests for player choice biases
- [ ] Conditional probability analysis

### Phase 4 — Adaptive Computer Strategies

- [ ] Random computer strategy
- [ ] Frequency-based computer strategy
- [ ] Conditional probability-based prediction
- [ ] Markov chain-based prediction
- [ ] Performance comparison between strategies

---

## 🔬 Future Research Question

Can a computer improve its winning probability by learning patterns in a player's previous decisions?

For a uniformly random computer opponent, the theoretical probabilities of winning, losing, and drawing are equal:

| Outcome | Theoretical Probability |
|---|---|
| Player wins | 1/3 |
| Computer wins | 1/3 |
| Tie | 1/3 |

However, human decisions may exhibit preferences, biases, or sequential patterns.

Future versions of this project will investigate whether these patterns can be identified and exploited using statistical methods and predictive models.

---

## 👩‍💻 Author

**Maryam Akaberian, PhD**

Background in statistical physics, with interests in scientific computing, data analysis, statistical modeling, and machine learning.

This project is part of my Python and data science portfolio, combining programming practice with interactive application development and future statistical investigations.

- GitHub: [maryamakaberian](https://github.com/maryamakaberian)

---

*This project is under active development.*
