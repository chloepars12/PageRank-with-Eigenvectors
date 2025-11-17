PageRank Algorithm Implementation
COMP3009 – Applied Mathematics for Data Science & AI
Date: November 13, 2025
Authors: Chloe Parsons, Emily Canvasser, Ahadu Yilma
Overview
This project implements the PageRank algorithm for a small network of four web pages (A, B, C, D).
The algorithm models page importance based on inbound links, using Markov chain steady-state
probabilities. The implementation follows the mathematical PageRank framework using eigenvector
computation rather than iterative approximation.
What the Program Does
1. Builds an adjacency matrix representing page-to-page links.
2. Converts it into a column-stochastic matrix (each column sums to 1).
3. Applies the Google damping factor (0.85) to create the Google Matrix.
4. Computes PageRank using the dominant eigenvector of the Google Matrix.
5. Normalizes the eigenvector so all values sum to 1.
6. Outputs final PageRank scores for pages A, B, C, and D.
Mathematical Background
Stochastic Matrix
A matrix where each column sums to 1. Represents the probability of moving from one page to another.
Damping Factor
Google uses a damping factor d = 0.85 to simulate a random jump:
G = dL + (1-d)/n * 1
This ensures:
- No dead ends
- No spider traps
- A unique steady-state distribution
Steady-State Condition
The PageRank vector r satisfies:
G r = r
Thus, r is the eigenvector corresponding to eigenvalue 1.
Key Features of the Code
- Handles dangling nodes (pages with no outgoing links).
- Computes PageRank using NumPy eigenvalue decomposition.
- Provides clear printed output to show matrix transformations.
Files Included
- GooglePageRank_COMP3009.py — main program implementing PageRank
- README.md — documentation

Output
The program prints:
- Adjacency matrix
- Stochastic matrix
- Google Matrix
- Final PageRank values
  
Conclusion
This project demonstrates how PageRank combines graph theory, linear algebra, probability,
and Markov chains using the eigenvector method for exact computation.


Authors
Chloe Parsons
Emily Canvasser
Ahadu Yilma
