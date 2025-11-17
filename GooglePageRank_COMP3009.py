"""
PageRank Calculation using Eigenvector Method
Authors: Chloe Parsons, Emily Canvasser, Ahadu Yilma
Course: COMP3009
Date: 11/13/2025

Description:
------------
This Python program computes the PageRank values for four web pages (A, B, C, D)
using the Google PageRank algorithm. It performs the following steps:

1. Creates an adjacency matrix representing the link structure between pages.
2. Normalizes the matrix so that each column becomes a probability distribution 
   (stochastic matrix).
3. Applies the damping factor to produce the Google Matrix G.
4. Initializes a uniform PageRank vector.
5. Computes PageRank using the eigenvector associated with eigenvalue λ = 1.
6. Outputs the final PageRank values for each page.

This implementation uses the eigenvector method instead of iteration.
"""
import numpy as np

# Pages
pages = ['A', 'B', 'C', 'D']
n = len(pages) #4x4 matrix so n = 4

# Step 1: Create adjacency matrix 
# Column = from, Row = to   linking each page according to the set up

print("#Step 1")
print("______________________________________________________________________________________")
L = np.array([
    [0, 0, 1, 1],  
    [1, 0, 0, 1],   
    [1, 1, 0, 1],  
    [0, 0, 0, 0]   
], dtype=float)
print(L)

# Step 2: Normalize columns to create stochastic transition matrix 
# (all non negative value that adds to 1 (It is a probability model)) 
print()
print("#Step 2")
print("______________________________________________________________________________________")
for j in range(n):
    col_sum = np.sum(L[:, j])
    if col_sum != 0:
        L[:, j] /= col_sum
    else:
        L[:, j] = np.ones(n) / n  # handle dangling nodes
    
    print(L)

# Step 3: Apply damping factor
print()
print("#Step 3")
print("______________________________________________________________________________________")
d = 0.85
G = d * L + (1 - d) / n * np.ones((n, n))

print("Printing Matrix after apply dumping factor")
print(G)

# Step 4: Initial PageRank vector
print()
print("#Step 4")
print("______________________________________________________________________________________")
r = np.ones(n) / n

print(r)

# Step 5: Fixed number of iterations with print
print()
print("#Step 5")
print("______________________________________________________________________________________")
# Step 5: Compute PageRank using eigenvectors
eigvals, eigvecs = np.linalg.eig(G)                # get eigenvalues and eigenvectors
idx = np.argmax(np.real(eigvals))                  # find index of eigenvalue closest to 1
r = np.real(eigvecs[:, idx])                       # steady-state eigenvector
r = r / np.sum(r)                                  # normalize to sum 1

print("\nPageRank values")
print(f"A: {r[0]:.4f}, B: {r[1]:.4f}, C: {r[2]:.4f}, D: {r[3]:.4f}")


# Step 6: Final PageRank values
print()
print("#Step 6")
print("______________________________________________________________________________________")
page_ranks = dict(zip(pages, r)) #storing it in Dictionary Data Structure (key and value)
print("\nFinal PageRank values:")
for page, rank in page_ranks.items():
    print(f"{page}: {rank:.2f}")
