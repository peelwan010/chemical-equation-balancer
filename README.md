# Chemical Equation Balancer

A Python command-line program that balances chemical equations automatically.

The program converts the chemistry problem into a math problem: it counts atoms in each compound, builds conservation equations, and solves them using linear algebra to find the correct coefficients.

This project was built as a learning exercise in parsing, problem decomposition, and applying mathematics to real-world problems.

---

## Features

- Automatically balances chemical equations  
- Supports multiple reactants and products  
- Uses exact arithmetic (no trial-and-error guessing)  
- Runs interactively until the user quits  

---

## Supported Input

- Neutral chemical compounds  
- Correct chemical capitalization (H, O, Na, Cl, etc.)  
- Integer subscripts (H2, O2, C6H12O6)  
- Single-level parentheses (e.g. Ca(OH)2)  

---

## Not Supported

- Nested parentheses (e.g. K4[Fe(CN)6])  
- Ionic charges (Na+, SO4^2-)  
- State symbols ((s), (l), (g), (aq))  
- Lowercase element symbols (h2o)  
- Pre-balanced coefficients (2H2 + O2)  

Invalid or unsupported input raises an error instead of producing incorrect chemical results.

---

## How to Run

1. Install dependencies  
   pip install -r requirements.txt

2. Run the program  
   python cli.py

3. Enter equations when prompted. Type q to quit.

---

## Example

Input:  
H2 + O2 -> H2O

Output:  
2H2 + O2 -> 2H2O

---

## How It Works

1. The input equation is split into reactants and products.  
2. Each compound is parsed to count atoms of each element.  
3. For each element, a conservation equation is created.  
4. These equations are assembled into a matrix.  
5. The matrix nullspace is computed to find valid coefficient ratios.  
6. The result is scaled to the smallest whole-number coefficients.

---

## Project Structure

chemical-equation-balancer/  
├── balancer/  
│   ├── __init__.py  
│   └── balance.py  
├── cli.py  
├── requirements.txt  
└── README.md  

---

## License

MIT
