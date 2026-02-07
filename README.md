\# Chemical Equation Balancer



A Python command-line program that balances chemical equations automatically.



The program converts the chemistry problem into a math problem: it counts atoms

in each compound, builds conservation equations, and solves them using linear

algebra to find the correct coefficients.



This project was built as a learning exercise in parsing, problem decomposition,

and applying mathematics to real-world problems.



\## Features



\- Automatically balances chemical equations

\- Supports multiple reactants and products

\- Uses exact arithmetic (no trial-and-error guessing)

\- Runs interactively until the user quits



\## Supported Input



\- Neutral chemical compounds

\- Correct chemical capitalization (H, O, Na, Cl, etc.)

\- Integer subscripts (H2, O2, C6H12O6)

\- Single-level parentheses (e.g. Ca(OH)2)



\## Not Supported



\- Nested parentheses (e.g. K4\[Fe(CN)6])

\- Ionic charges (Na+, SO4^2-)

\- State symbols ((s), (l), (g), (aq))

\- Lowercase element symbols (h2o)

\- Pre-balanced coefficients (2H2 + O2)



Invalid or unsupported input raises an error instead of producing incorrect

chemical results.



\## How to Run



1\. Install dependencies:



pip install -r requirements.txt



2\. Run the program:



python cli.py



3\. Enter equations when prompted. Type `q` to quit.



Example session:



Chemical Equation Balancer  

Type 'q' to quit.



Enter equation: H2 + O2 -> H2O  

2H2 + O2 -> 2H2O



Enter equation: Fe + O2 -> Fe2O3  

4Fe + 3O2 -> 2Fe2O3



Enter equation: q  

Goodbye!



\## How It Works



1\. The input equation is split into reactants and products.

2\. Each compound is parsed to count atoms of each element.

3\. For each element, a conservation equation is created:

&nbsp;  atoms on the left minus atoms on the right equals zero.

4\. These equations are assembled into a matrix.

5\. The nullspace of the matrix is computed to find valid coefficient ratios.

6\. The result is scaled to the smallest whole-number coefficients and printed.



This approach guarantees a correct balance when a solution exists, without

guessing coefficients.



\## Example



Input:  

CH4 + O2 -> CO2 + H2O



Output:  

CH4 + 2O2 -> CO2 + 2H2O



\## Project Structure



chemical-equation-balancer/

├── balancer/

│   ├── \_\_init\_\_.py

│   └── balance.py

├── cli.py

├── requirements.txt

└── README.md



\## Future Improvements



\- Support nested parentheses using a stack-based parser

\- Improve input validation and error messages

\- Add automated tests

\- Package as a reusable Python module



\## License



MIT



