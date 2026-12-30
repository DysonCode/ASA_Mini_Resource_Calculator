# ASA Mini Resource Calculator

A modular Python crafting calculator for *ARK: Survival Ascended*. It calculates multi-tier raw material requirements and maximum craftable yields across crafting stations with different modifiers.

## Current Features

- **Multi-tier material calculation:** Recursively resolves intermediate crafted items (such as Sparkpowder and Narcotics) down to raw base materials.
- **Max yield calculation:** Computes maximum craftable units and leftover inventory from available ingredients.
- **Data-driven stations & aliases:** Station modifiers (Mortar & Pestle, Chemistry Station) and shorthand aliases live in JSON rather than hardcoded logic.
- **Case-insensitive lookup:** Normalizes recipe names and handles invalid inputs with explicit validation errors.
- **Decoupled engine & tests:** Core calculation math is separated from the CLI and covered by `pytest` unit tests.

## Project Structure

```text
ASA_Mini_Resource_Calculator/
├── backend/
│   ├── core/
│   │   ├── __init__.py
│   │   ├── calculator.py      # CraftingEngine class (pure logic)
│   │   └── recipes.json       # Stations, recipes, and aliases
│   ├── tests/
│   │   └── test_calculator.py # pytest unit tests
│   ├── cli.py                 # Terminal interface
│   └── requirements.txt
└── README.md
```

## Getting Started

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/DysonCode/ASA_Mini_Resource_Calculator.git](https://github.com/DysonCode/ASA_Mini_Resource_Calculator.git)
   cd ASA_Mini_Resource_Calculator
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .\.venv\Scripts\Activate.ps1
   # macOS / Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r backend/requirements.txt
   ```

4. **Run the CLI or tests:**
   ```bash
   cd backend
   python cli.py
   python -m pytest
   ```

## Roadmap

- [x] Refactor core calculation logic out of the CLI and add unit tests
- [ ] Expose calculation endpoints via a FastAPI REST API
- [ ] Migrate recipe and station data from JSON into Neo4j
- [ ] Build an interactive React + TypeScript dependency graph UI and deploy
