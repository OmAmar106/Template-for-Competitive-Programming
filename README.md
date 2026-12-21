# Competitive Programming Python Snippets

This repository contains a collection of Python,CPP code snippets and templates, Hacking Test Case Generator, Stress Tester, and a code to json format converter designed to assist with competitive programming and a lot more. These snippets cover a range of algorithms, data structures, and problem-solving techniques commonly used in competitive programming contests. This repository will mostly benefit people who do CP in Python.

## Overview

- Python Snipeets
- CPP Snippets
- Code to json converter
- Stress Tester
- Hack Generator
- Other Templates

## Current Contents

- **Python**:
    The repository includes the following code snippets in the python version:

    - **CP**: FastIO, with solve function for multiple test cases, with hashing, gcd and lcm snippet.
    - **TCP**: CP Snippet for a single testcase, particularly for Atcoder Problems.
    - **DETCP**: CP Snippet with logs, and I/O from files.
    - **String Hashing(shclass)**: String Hashing.
    - **Fenwick Sorted List(fsortl)**: Fenwick Tree Based Sorted List, slow when numbers are large O(n^(1/2)).
    - **Bucket Sorted List(bsortl)**: Bucket based sorted list O(n^(1/2)) - Well Tested.
    - **AVL Sorted List(asortl)**: AVL Tree based sorted list O(log n).
    - **Number Theory 1(numtheory)**: 
        - **miller_isprime**: Calculates if a number is prime or not in 7log2n, better for bigger numbers.
        - **is_prime**: Checks if number if prime or not in root n.
        - **sieve**: Precomputes primes upto the given number.
        - **all_fact**: Returns a sorted list of all factors of the given number in root n.
        - **prime_factors_slow**: Returns prime factors in root n
    - **Number Theory 2(numfast)**:
        - **prime_factors**: Returns the prime factors in the form of a Counter in log n.
        - **all_factors**: Returns all factors of a number in log n + (num of fact) complexity.
    - **Number Theory 3(numrare)**:
        - **pollard_rho**: Returns a random factor of n.
        - **miller_pollard_rho**: Miller along with combination of pollard rho.
        - **prime_factors_large**: Probablistic algo, returns prime factors in n^(1/4).
        - **Discrete Log**: returns smallest x such that pow(a,x,mod)=b
        - **extended_gcd**: Extended GCD. **
        - **composite_crt**: Chinese Remainder Theorem. **
        - **phi**: Computes Phi(n) for all n. **
        - **phi_large**: Computes Phi(n) in O(count(prime factors)).
        - **mobius_sieve**: Computes the Mobius function mu(n) for all n up to N in O(N) (mu(1)=1, 0 if n has a squared prime factor, (-1)^k if n is a product of k distinct primes).
        - **mobius_invert**: Given g(n)=sum of f(d) over all d|n, recovers f(n)=sum of mu(n/d)*g(d) over all d | n, for all n up to N in O(N log N).
    - **Number Theory 4(numrare2)**:
        - **tonelli_shanks**: Finds square roots modulo a prime.
        - **generalized_tonelli_shanks**: Finds square roots modulo an odd prime power.
        - **discrete_sqrt_2**: Finds square roots modulo a power of 2.
        - **discrete_sqrt_zero**: Finds all solutions to x^2 = 0 (mod p^k).
        - **discrete_sqrt_prime**: Finds all square roots modulo a prime power.
        - **discrete_sqrt**: Finds all square roots modulo an arbitrary positive integer using CRT.
        - **jacobi**: Computes the Jacobi symbol (a/n) for odd n > 0 in O(log n).
        - **is_square**: Checks if a is a square modulo an odd prime p.
        - **lucy_dp**: returns small[v] = pie(v) and large[i] = pie(n//i) where pie(x) = number of prime less than x in n^(3/4) log n
    - **Number Theory 5(nummat)**:
        - **Transpose**: Transpose.
        - **matmul**: Matrix Multiplication.
        - **matpow**: Power of a matrix.
        - **gauss**: Solves Linear Equations.
    - **Linear Algebra**:
        - **solve_quadratic**: Solves ax2+bx+c=0 for integer roots.
        - **solve_cubic**: Solves ax3+bx2+cx+d=0 for integer roots.
        - **compute_rank**: Computes rank of a matrix using Gaussian Elimination.
        - **Xor Basis**: Returns array of elements such that any element added to the data structure can be made using their combination.
        - **Simplex Bland**: Solves LPP Problems using Simplex Method.
        - **s_lr**: Computer Summation of i**power for l<=i<=r, given power<=3
        - **berlekamp_massey**: Finds the shortest linear recurrence for a given sequence in O(n^2).
        - **linear_rec**: Computes the k-th term of a linear recurrence in O(L^2 log k) using polynomial exponentiation.
    - **Linear Algebra 2**:
        - **Interpolate**: Given k+1 points ((xi,f(xi))) of a polynomial of k degree, it returns the coeffecients c0,c1,...,ck
        - **Lagrange Interpolation (bad)**: Given k+3 points (f(xi)) of a polynomial of k degree with atmost one error, it returns the index of the point with the error
    - **Sparse Table**: Sparse Table.
    - **SegmentTree(SegmentNode)**: Has Nodes, easier to update.
    - **SegmentTree(SegmentOther)**: Lazy Propogated Segment Tree for all operations.
    - **2-D SegmentTree**: 2-D Segment Tree.
    - **bootstrap**: Code snippet to make recursion possible in python.
    - **tries**: Tries
    - **Binary Indexed Tree(BIT)**: Binary Indexed Tree.
    - **Segment Tree(Segment Point)**: Segment Tree with point updates.
    - **Segment Tree Recursive(RecSegTree)**: Lazy Recursive Segment Tree. (Easier to modify but slower)
    - **Convex Hull(hull)**: Convex Hull, with three different implementations.
        - **Convex Hull**: Need to define the max values of ai, bi (N).
        - **CHT**: Lines must come in Increasing order.
        - **LiChao**: Need to define range of query (log N). (Ideal)
    - **BitArray**: Bitarray.
    - **Combinatorics(pnc)**: Combinatorics.
        - **fac**: Factorial
        - **fac_inv**: Inverse of Factorial
        - **combi**: nCr
        - **permu**: nPr
        - **catalan**: (1/(n+1)) * (2nCn)
        - **inv**: Inverse of n
        - **derangements**: Number of permutations of n objects where no object appears in its original position
        - **stiring_1**: Number of permutations of first n elements such that it has exactly k cycles
        - **bell**: Number of ways to partition n elements into <= k non empty subsets
        - **stirling_2**: Number of ways to partition n elements into k non-empty subsets
        - **partition**: Ways to partition n into k or fewer parts of size 1 or greater
        - **Lucas nCk**: Used to find nCk for huge n and k modulo p in log p(n)
        - **beggar**: number of ways to choose k elements >= 0 such that their sum is n
        - **eularian_number**: number of ways a permutation of n numbers has exactly k ascents (p[i]<p[i+1]) or k descents(p[i]>p[i+1]) or k excedances (p[i]>i)
        - **cayley's formula**: number of labeled forests on n vertices with k connected components where nodes 1,2,...,k are in different components
        - **cayley's generalized formula**: Number of trees that can be created given k components each with their size by combining them
    - **Diophantine Equation(dpheq)**: Solving Linear Equation.
    - **Disjoint Set Union(DSU)**: Also has the Union Find implementation.
    - **Geometry**:
        - **onSegment**: returns True if q lies on pr
        - **orientation**: Checks orientation of p,q,r
        - **doIntersect**: Checks if two line segments intersect
        - **get_2dline**: Returns normalized 2d line
        - **is_parallel**: Checks if lines are parallel
        - **is_same**: Checks if two lines are same
        - **collinear**: Checks if three points are collinear
        - **intersect**: Returns intersection point of 2 lines
        - **rotate**: Rotates point p around origin by thetha(radians)
        - **perimeter**: Gives perimeter of a polygon
        - **area**: Polygon area (shoelace formula)
        - **centroid**: Returns the centroid of a polygon
        - **is_in_circle**: checks if point p is inside circle centered at c with radius r
        - **incircle_radius**: Radius incircle of triangle
        - **circumecircle_radius**: Radius of circumcircle
        - **Convex Hull**: Returns minimal set of points, within which all other points are contained
    - **Fast Fourier Transformation(FFT)**: Polynomial Multiplication.
    - **XOR_dict**: Dictionary Having inbuilt hashing, has Xdict and Xset.
    - **Persistent Segment Tree(perseg)**: Persistent Segment Tree.
    - **Binary Trie(b_trie)**: Trie with each node having two children, faster.
    - **Heavy Light Decomposition(hld)**: Segment Tree Based Implementation.
    - **BWT**: Burrow's Wheeler Transform Returns last character of sorted array of all rotations
    - **String Functions(sf)**:
        - **KMP**: Longest Prefix Matching ending at position i.
        - **Z-function**: Longest Prefix Matching starting at position i.
        - **Manacher's Algorithm**: Longest Palindrome.
        - **Suffix Array**: Suffix Array. **
            - **SuffArr**: O(N) theoretical complexity but slower
            - **SuffArray**: O(NlogN) but faster, due to less constant time
        - **LCP**: Longest common prefix between adjacent elements in Suffix Array.
    - **Graph 1(graphadv)**:
        - **Binary Lifting**: Binary Lifting.
        - **Virtual Tree**: Auxillary/Virtual Tree **
    - **Graph 2(2sat)**:
        - **2-SAT**: 2 Sat implementation.
        - **Strongly Connected Component**: Finds the different SCCs. **
        - **DAG to SCC**: Converts a DAG to a SCC using minimum number of edges and returns the edges
        - **Khan's Algorithm**: Topological Sorting.
    - **Graph 3(graphflattern)**:
        - **Flattening of Tree**: Flattens tree using DFS.
        - **Bipartite Graph**: Bipartite Graph.
    - **Graph 4(graphoth)**:
        - **Euler's Path**: Euler's Path. **
        - **Topological Sorting**: Better Topological Sorting.
        - **Floyd Warshall**: All Pairs shortest distance.
        - **Bellman Ford**: Single to All.
    - **Graph 5(graph)**:
        - **Djikstra**: Djikstra.
        - **Breadth First Search**: BFS.
        - **Depth First Seatch**: DFS.
    - **Graph 6(dfsin)**: DFS within the main.
    - **Graph 7(graph_dmgt)**: For undirected graphs
        - **Bridges**: Finds all the bridges in the graph.
        - **lowlink**: Returns all the articulation points and bridges in iterative way. **
        - **domintor_tree**: Returns dominator tree from root, edge from i to j means every path from root to j visits i, works for directed graph as well
        - **tarjan**: Returns tin, tout and low.
        - **find_2ecc**: Returns the Two Edge Connected Component. **
    - **Graph 8(graph_decom)**: Centroid Decompositon (Similar to Merge Sort)
        - **Shallowest Decomposition Tree**: O(N) Decomposition
        - **Centroid Decomposition Tree**: O(N log N) Standard Decomposition
    - **Graph 9(graphflow)**: Graph Flow
        - **MinCut**: Minimum Edges to be removed to disconnect source s from a sink t
        - **Dinic**: Maximal graph flow V2E
        - **HLPP**: Maximal Graph flow V2root(E)
    - **Graph 10(graphmatch)**: Maximal Bipartite Matching
        - **Kuhn's Algorithm**: E*V
        - **Hopcroft Karp Algorithm**: E*root(V) - Maximal Bipartite Matching -> return min vertex cover/ max edges
    - **Graph 11(lct)**: LCT
        - **Link Cut Tree**: O(log n) complexity to remove, create edge, check connectivity, distance, need to add more such functions
    - **utils**: Smaller Less relevant function and other constants and graph input.
    - **Persistent Disjoint Setunion(perdsu)**: Persistent Disjoint Setunion.
    - **Merge Sort Tree(sorttree)**: Merge Sort Tree.
    - **2-D Binary Indexed Tree(2DBIT)**: 2- Dimensional Binary Indexed Tree.
    - **Mono Deque**: Monotonic Deque, gives the cumulative assosciative function value of the elements within the deque in amortized O(1).
    - **Suffix Automaton(sautomaton)**: Online String Data Structure: All_occurence, Missing_Substring, LCSubstring, AllSubstring, kth distinct, count distinct, count occurences, is_substring, add.
    - **KMP Automaton(sautomaton)**: Online String Data Structure: Tells if its a pattern in some other string or number of strings in which it is a pattern atleast once
    - **Square Root Decomposition(sqrt)**: Precompute answers of root n windows and answer queries in root n.
    - **DP Optimizations**:
        - **Knuth's Optimization**: 
        
            dp[i][j] = min(dp[i][k]+dp[k+1][j] over all k)+cost(i,j)
        
            Condition: 
                
                For all a<=b<=c<=d:
                	cost(a,c)+cost(b,d)<=cost(a,d)+cost(b,c)
                opt[l][r-1] <= opt[l][r] <= opt[l+1][r]
        
        - **Divide and Conquer Optimization**:
            
            dp[i][j] = min(dp[l][j-1]+cost(l,i) over all l)
            
            Condition:
            
                opt[i][j] <= opt[i][j+1]
    - **FWHT**: Convolution such that ans[i] = summation of a[j]*b[k], where j logical condition k = i
    - **Roll Back DSU**: DSU with option to roll back (stack like).
    - **Partially Persistent DSU**: No option to branch from in between version, but faster.
    - **Offline Dynamic Connectivity**: Add and Remove edges, and check DSU properties in between.
    - **Treap**: Treap
    - **Min Cost Max Flow**: Minimum cost that can be used while maximizing the flow
        - **MCMF**: To be used when the flow in between edges is non constant, O(F E V)
        - **Hungarian**: To be used when flow is constant, and you have a cost matrix O(n3)
    - **2-D Prefix Sum (Prefix 2D)**: 2D prefix class for matrix with query function
    - **RSK Correspondence(RSK)**:
        - **Partitions**: Generates integer partitions in non-increasing order.
        - **Young Diagram Operations**: Conjugate, transpose, hook lengths, Durfee square, containment and self-conjugacy.
        - **Standard Young Tableaux**: Counts standard Young tableaux using the Hook Length Formula.
        - **RSK Shape Counting**: Counts permutations corresponding to a given Young diagram using the Robinson-Schensted correspondence.
        - **LIS/LDS Counting**: Counts permutations with exact, at most, or at least LIS/LDS lengths.
        - **LIS/LDS Distributions**: Computes the number of permutations grouped by their LIS or LDS lengths.
        - **Greene's Theorem**: Computes maximum union sizes of disjoint increasing or decreasing subsequences.
- **CPP**:
    The repository includes the following code snippets in the CPP version:

    - **CP**: FastIO, with solve function for multiple test cases, with hashing, gcd, lcm, pbds snippet.
    - **String Hashing(shclass)**: String Hashing.
    - **Fenwick Sorted List(fsortl)**: Fenwick Tree Based Sorted List, slow when numbers are large.
    - **Number Theory(numtheory)**: 
        - **matmul**: Matrix Multiplication
        - **matpow**: Power of a matrix
        - **mod_exp**
        - **sieve**
        - **isprime**
        - **all_factors**
        - **sieve_unique**
        - **prime_factors**
        - **mod_inverse**
    - **Sparse Table**: Sparse Table.
    - **Sorted List(sortl)**: sorted list using ordered multiset.
    - **SegmentTree**: Lazy Propogated Segment Tree for all operations.
    - **tries**: Tries
    - **Binary Indexed Tree(BIT)**: Binary Indexed Tree.
    - **Segment Tree(Segment Point)**: Segment Tree with point updates.
    - **Persistent Segment Tree(perseg)**: Persistent Seg Tree
    - **Convex Hull(hull)**: Convex Hull, with two different implementations.
    - **Combinatorics(pnc)**: Combinatorics.
    - **Diophantine Equation(dpheq)**: Solving Linear Equation.
    - **Disjoint Set Union(DSU)**: Also has the Union Find implementation.
    - **Geometry**: All Geometry formulas.
    - **Fast Fourier Transformation(FFT)**: Polynomial Multiplication.
    - **Persistent Segment Tree(perseg)**: Persistent Segment Tree.
    - **Graph 1 (bgraph)**: DFS, BFS, Dijkstra
    - **Graph 2 (graphoth)**: TopoSort
    - **Merge Sort Tree(sorttree)**: Merge Sort Tree.
    - **Rollback/Partially Persistent DSU (rbdsu)**: Rollback and Partially Persistent DSU.
    - **Treap**: Treap
    - **Graph 9(graphflow)**:
        - **Hopcroft Karp Algorithm**: E*root(V) - Maximal Bipartite Matching
    - **HLD**: HLD
    - **FWTH**: FWHT
    - **Link Cut Tree**: LCT

- **Kotlin**:
    The repository includes the following code snippets in the Kotlin version:

    - **CP**: FastIO, with solve function for multiple test cases, with hashing, gcd and lcm snippet.

## Note:
Website to convert the .json format to appropriate codes: 
https://json-to-zip-codes-converter.onrender.com/ (website might take some time to load)

Github Repository of the same:
https://github.com/OmAmar106/JSON-To-Zip-Codes-Converter

## Definitions
- **Extended GCD**: Computes x,y,gcd(a,b) such that ax+by=gcd(a,b).
- **Chinese Remainder Theorem**: given a mod m and a mod m1, m and m1, it returns smallest possible value of a.
- **Phi(n)**: Number of Integers less than n coprime with n
- **Suffix Array**: Starting position of Suffixes sorted according to there lexographical value
- **Max Flow Problems**: Max Flow that can go from start to end without exceeding capacity
- **Auxillary/Virtual Tree**: Create a subtree given a set of edges, by adding all possible LCAs.
- **SCC**: Connected Components, such that any vertex is reachable from any other vertex within the component.
- **Euler's Path**: Visit every edges exactly once, start and end can be different.
- **Bridges**: Edges which on removal increases number of components.
- **Articulation Points**: Vertex which on removal increase number of components.
- **2ECC**: Divides graph into subgraphs, where two elements within the same component share a cycle.
- **Maximal Bipartite Matching**: max edges without shared vertices = min vertices so every edge touches one chosen vertex.

## In Progress

- Additional algorithms and data structures will be added over time to expand the utility of the repository. Issue Raising for new snippets are welcome.

## Usage

To integrate these snippets into Visual Studio Code:

1. Open Visual Studio Code.
2. Navigate to the `python.json` file located in the AppData directory.
3. Copy and paste the relevant snippets from this repository into the `python.json` file.

## Steps to Update

1. Add snippet in ChangeSnippetToJson file.
2. Generate Snippet.
3. Remove snippet from the file.
4. Update README.md with the new added function.
5. Add the snippet to python.json.
6. Copy the python.json file to python.jsonc.
7. Push the file.

Happy coding!
