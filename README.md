# Animal Classifier (Pygame)

An interactive animal classification project built with **Python**, **Pygame**, and **scikit-learn**.  
The user selects animals on screen, and an AI model predicts which animal is selected.

---

## Description

The program displays a jungle scene where the user can click and drag to draw a rectangle around an animal.  
From the selected area, the program extracts size, position, and color features and uses a **Random Forest classifier** to predict the animal type.

Predictions are printed to the console with a confidence score.  
The AI model is **not fully accurate** and is trained on a small dataset, so incorrect predictions are expected.

---

## How It Works

When a rectangle is drawn, the following features are used for prediction:
- Width and height
- Area and aspect ratio
- Average RGB color of the selected region
- Vertical screen position (`y` coordinate)

If the prediction confidence is too low, the result is classified as **background**.

---

## Animal Classes

- giraff
- elephant
- lion
- monkey
- B_bird (big bird)
- S_bird (small bird)

---

## Controls

- **Mouse drag** — Select an animal
- **Mouse release** — Run classification
- **Play / Back buttons** — Navigate menus
- **Close window** — Exit

---

## Button Class

A custom `Button` class (`Button.py`) is used to create interactive menu buttons.  
It handles rendering, hover effects, and click detection.

---

## Data & Assets

- Marked selections are saved to `animal_coords.json`
- Image assets are required for the background and buttons
- The project will not run correctly if images are missing

---

## Known Limitations

- AI predictions are approximate and not reliable
- The model is trained on very limited data
- No validation is performed for invalid selections
- Output is shown in the console, not on screen

---

## Requirements

- Python 3
- pygame
- numpy
- scikit-learn

Install dependencies:
```bash
pip install pygame numpy scikit-learn
