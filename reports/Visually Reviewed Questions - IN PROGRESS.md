# Visually reviewed questions — work in progress

This is a partial dataset, not a complete compendium. Generated only from `data/questions.json`. Original papers remain in `sem7/`; uncertain wording is marked and flagged for review.

## CS2009-2026-Sessional1-QasimJan-Q1

CS2009 | Qasim Jan | Sessional 1 | 2026 | Question 1 | Marks: 14

For each of the functions below, determine its Θ(g(n)) class using the tightest possible g(n) in your answer. Provide proof for your answer and draw asymptotic graph.
(a) 2(n³/8 − 3n² + 3n)
(b) √(8n² + 2n − 3)

Topic: Asymptotic notation | Needs review: no

[Original scan](../sem7/Design%20and%20Analysis%20of%20Algorithms/Qasim%20Jan/Sessional1/Sessional%201%20Qasim%20Jan%20Spring%202026.jpg)

## CS2009-2026-Fall-Sessional1-QasimJanBilalKhan-Q1

CS2009 | Qasim Jan and Bilal Khan | Sessional 1 | 2026 | Question 1 | Marks: 6

(i) Mathematically prove: 2ⁿ⁺¹ = O(2ⁿ)?
(ii) Disprove: 2²ⁿ = O(2ⁿ)?

Topic: Asymptotic notation | Needs review: no

[Original scan](../sem7/Design%20and%20Analysis%20of%20Algorithms/Qasim%20Jan%20%26%20Bilal%20Khan/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Qasim%20Jan%20%26%20Bilal%20Khan%202026%20Page%2001.jpg)

## CS2009-2026-Fall-Sessional1-QasimJanBilalKhan-Q2

CS2009 | Qasim Jan and Bilal Khan | Sessional 1 | 2026 | Question 2 | Marks: 6

Briefly write the Time Complexity of following f(n) and give brief reason.
(a) n2 + ....................... + 9 + 4 + 1
(b) 1000 n² + 30(3ⁿ) + 30n(2ⁿ)
(c) 2¹⁰ + 3⁵

Topic: Asymptotic notation | Needs review: yes

[Original scan](../sem7/Design%20and%20Analysis%20of%20Algorithms/Qasim%20Jan%20%26%20Bilal%20Khan/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Qasim%20Jan%20%26%20Bilal%20Khan%202026%20Page%2001.jpg)

## CS2009-2026-Final-QasimJan-Q1

CS2009 | Qasim Jan | Final | 2026 | Question 1 | Marks: 6

Answer the following questions:
(a) Explain Big O, Big Omega and Theta notations. [3 marks]
(b) What are the features of an efficient algorithm? Explain with an example. [3 marks]

Topic: Asymptotic notation and algorithm efficiency | Needs review: no

[Original scan](../sem7/Design%20and%20Analysis%20of%20Algorithms/Qasim%20Jan/Finals/Final%20Qasim%20Jan%20Spring%202026%20Page%2001.jpg)

## CS2009-2026-Final-QasimJan-Q4

CS2009 | Qasim Jan | Final | 2026 | Question 4 | Marks: 10

Consider A₁ = 5 × 4, A₂ = 4 × 6, A₃ = 6 × 2, A₄ = 2 × 7. Use the Matrix Chain Order Algorithm to:
1. Fill the DP table m[i][j] (minimum number of scalar multiplications).
2. Print the optimal parenthesization using the s[i][j] table.
3. Draw the tree structure for the optimal parenthesization.

Topic: Dynamic programming and matrix chain multiplication | Needs review: no

[Original scan](../sem7/Design%20and%20Analysis%20of%20Algorithms/Qasim%20Jan/Finals/Final%20Qasim%20Jan%20Spring%202026%20Page%2001.jpg)

## CS2009-2026-Final-QasimJan-Q7

CS2009 | Qasim Jan | Final | 2026 | Question 7 | Marks: 15

A telecommunications company is tasked with laying fiber-optic cables to connect 8 rural towns. The towns are connected by a set of potential roads with the following costs. Vertices (towns): {1, 2, 3, 4, 5, 6, 7, 8}.

Undirected weighted edges (u, v, cost): (1,2,11), (1,3,13), (1,5,2), (2,3,15), (2,4,8), (2,5,12), (2,7,6), (4,5,14), (4,7,10), (4,8,17), (5,8,[[unreadable]]), (6,7,21), (6,8,7), (7,8,11). The original diagram contains handwriting; the weight on edge (5,8) cannot be verified as printed.

1. Identify and justify the most suitable greedy strategy for solving this problem.
2. Find a minimum spanning tree that connects all the towns.
3. Highlight edges that are included.

Topic: Greedy algorithms and minimum spanning trees | Needs review: yes

[Original scan](../sem7/Design%20and%20Analysis%20of%20Algorithms/Qasim%20Jan/Finals/Final%20Qasim%20Jan%20Spring%202026%20Page%2002.jpg)

## CS2009-2026-Sessional1-QasimJan-Q2

CS2009 | Qasim Jan | Sessional 1 | 2026 | Question 2 | Marks: 6

Compute the f(n) for the following algorithm using summation series.
```
NESTED-LOOPS()
for i ← 1 to n
  do
    for j ← 1 to 2i
      do k = j [[unreadable]]
        while (k ≥ 0)
          do k = k − 1 [[unreadable]]
```

Topic: Loop analysis and summations | Needs review: yes

[Original scan](../sem7/Design%20and%20Analysis%20of%20Algorithms/Qasim%20Jan/Sessional1/Sessional%201%20Qasim%20Jan%20Spring%202026.jpg)

## CS2009-2026-Fall-Sessional1-QasimJanBilalKhan-Q3

CS2009 | Qasim Jan and Bilal Khan | Sessional 1 | 2026 | Question 3 | Marks: 6

Give an analysis of following program segment in Asymptotic Notation.
```cpp
a = 0;
for (i=1; i < n; i++)
  for (j=1; j < i * i; j++)
    for (k=1; k < j; k++)
    {
      cin>>a;
      if (a % 2 == 0)
        break;
    }
```

Topic: Loop complexity analysis | Needs review: no

[Original scan](../sem7/Design%20and%20Analysis%20of%20Algorithms/Qasim%20Jan%20%26%20Bilal%20Khan/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Qasim%20Jan%20%26%20Bilal%20Khan%202026%20Page%2001.jpg)

## CS2009-2026-Final-QasimJan-Q2

CS2009 | Qasim Jan | Final | 2026 | Question 2 | Marks: 4

Solve the following recurrence using the Master Theorem:
(a) T(n) = 3T(n/3) + 5. [4 marks]

Topic: Recurrence relations | Needs review: no

[Original scan](../sem7/Design%20and%20Analysis%20of%20Algorithms/Qasim%20Jan/Finals/Final%20Qasim%20Jan%20Spring%202026%20Page%2001.jpg)

## CS2009-2026-Sessional1-QasimJan-Q3

CS2009 | Qasim Jan | Sessional 1 | 2026 | Question 3 | Marks: 10

Solve the following recurrence relations.
(a) T(n) = 4T(n/2) + n²√n
(b) T(n) = T(n − 1) + n²

Topic: Recurrence relations | Needs review: no

[Original scan](../sem7/Design%20and%20Analysis%20of%20Algorithms/Qasim%20Jan/Sessional1/Sessional%201%20Qasim%20Jan%20Spring%202026.jpg)

## CS2009-2026-Fall-Sessional1-QasimJanBilalKhan-Q4

CS2009 | Qasim Jan and Bilal Khan | Sessional 1 | 2026 | Question 4 | Marks: 6

Use the substitution or recursion tree method to prove a tight asymptotic Big bound (O-notation) on the solution to the recurrence:
T(n) = 7T(3n/22.5) + n²

Topic: Recurrence relations | Needs review: no

[Original scan](../sem7/Design%20and%20Analysis%20of%20Algorithms/Qasim%20Jan%20%26%20Bilal%20Khan/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Qasim%20Jan%20%26%20Bilal%20Khan%202026%20Page%2001.jpg)

## CS2009-2022-Final-Basit-Q1

CS2009 | Fazl-e-Basit | Final Exam | 2022 | Question 1 | Marks: 8

(a) Design a recursive algorithm in C++ to print all the elements of Singly Link List. On every recursive call, only one node value must be printed. No credit will be given if you use any kind of loop. [3+2+3]
(b) Extract the recurrence relation from the recursive algorithm you wrote in part (a).
(c) Solve the recurrence found in part (b).

Topic: Recurrences and recurrence solving | Needs review: yes

[Original scan](../sem7/Design%20and%20Analysis%20of%20Algorithms/Fazl-e-Basit/Finals/Facebook%20Final%20Exam%20Fazl-e-Basit%202022%20Page%2001.jpg)

## CS2009-2026-Fall-Sessional1-QasimJanBilalKhan-Q5

CS2009 | Qasim Jan and Bilal Khan | Sessional 1 | 2026 | Question 4 (second occurrence) | Marks: 6

Write down the recursive Pseudo Code for finding the Xᴺ. Assuming the value of X and N is specified as an argument to a recursive function. Write down its recurrence and finally find its time complexity.

[The source labels this question 4 a second time; the header says there are five questions.]

Topic: Recursion | Needs review: yes

[Original scan](../sem7/Design%20and%20Analysis%20of%20Algorithms/Qasim%20Jan%20%26%20Bilal%20Khan/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Qasim%20Jan%20%26%20Bilal%20Khan%202026%20Page%2001.jpg)

## CS2009-2026-Final-QasimJan-Q6

CS2009 | Qasim Jan | Final | 2026 | Question 6 | Marks: 10

An organization has 6 different tasks to complete. Each task i requires tᵢ hours to finish, has a deadline dᵢ hours from now, and yields a profit pᵢ if completed before or on its deadline. You can only work on one task at a time. Either to start a task or leave. No other option.

| Task | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Hour (tᵢ) | 2 | 1 | 3 | 2 | 1 | 2 |
| Deadline (dᵢ) | 4 | 1 | 2 | 5 | 3 | 6 |
| Profit (pᵢ) | 50 | 20 | 100 | 70 | 30 | 40 |

1. Identify suitable algorithmic strategies, solve this problem and find the optimal task schedule.
2. Clearly list selected tasks, their start/end time, total hours, total profit.

Topic: Scheduling and algorithmic strategies | Needs review: no

[Original scan](../sem7/Design%20and%20Analysis%20of%20Algorithms/Qasim%20Jan/Finals/Final%20Qasim%20Jan%20Spring%202026%20Page%2001.jpg)

[Original scan](../sem7/Design%20and%20Analysis%20of%20Algorithms/Qasim%20Jan/Finals/Final%20Qasim%20Jan%20Spring%202026%20Page%2002.jpg)

## CS2009-2026-Final-QasimJan-Q5

CS2009 | Qasim Jan | Final | 2026 | Question 5 | Marks: 10

There are 40 students in a course and the teacher wants them to set alphabetical order of their name in the exam hall. Write an algorithm which takes minimum time to sort them. Also, give justification why your algorithm is efficient.

Topic: Sorting algorithms | Needs review: no

[Original scan](../sem7/Design%20and%20Analysis%20of%20Algorithms/Qasim%20Jan/Finals/Final%20Qasim%20Jan%20Spring%202026%20Page%2001.jpg)

## CS2009-2026-Final-QasimJan-Q3

CS2009 | Qasim Jan | Final | 2026 | Question 3 | Marks: 5

Derive the recurrence relation for the running time of Quick Sort and solve it for the worst case.

Topic: Sorting and recurrence relations | Needs review: no

[Original scan](../sem7/Design%20and%20Analysis%20of%20Algorithms/Qasim%20Jan/Finals/Final%20Qasim%20Jan%20Spring%202026%20Page%2001.jpg)

## CS3002-2025-Final-Sayyed-Amin-Q1

CS3002 | Dr. Ali Sayyed & Dr. M. Amin | Final Exam | 2025 | Question 1 | Marks: 20

(a) Explain the difference between conditionally secure and computationally secure. [5 marks]
(b) Explain the purpose and operation of cipher-block chaining (CBC). [5 marks]
(c) NUCESCrypt is a block cipher optimized for use in exam questions. It has a block size of 4 bits and a key length of 64 bits. Each block is represented as a single hexadecimal digit. The NUCESCrypt encryption function for a particular key K is given in the following table.

m: 0 1 2 3 4 5 6 7 8 9 a b c d e f
E_K(m): c 8 2 7 d 0 6 1 a e f 4 b 9 5 3

Decrypt the ciphertext provided below. Assume the message was encrypted using E_K under the ECB mode of operation. [5 marks]
(a) Ciphertext: c994f88
(d) You are responsible for designing, implementing and maintaining a user authentication service for a new e-commerce website. The website will include a marketplace for third party vendors, multiple methods of processing payments and is optimized for mobile and desktop computers. Describe and justify your design in detail. [5 marks]

Topic: Cryptography and encryption | Needs review: no

[Original scan](../sem7/Information%20Security/Dr.%20Ali%20Sayyed%20%26%20Dr.%20M.%20Amin/Finals/Final%20Dr.%20Ali%20Sayyed%20%26%20Dr.%20M.%20Amin%202025%20Page%2001.jpg)

## CS3002-2026-Fall-S1-AminJeehan-Q2(secondoccurrence)

CS3002 | Dr. Muhammad Amin, Ms. Sanaa Jeehan | Sessional 1 | 2026 | Question 2 (second occurrence) | Marks: 20

Consider the following 16-bit plaintext and 16-bit key for S-AES:
16-bit Plaintext, P: 1101 0111 0010 1000
16-bit Key, K: 0100 1010 1111 0100
a) Perform Key Expansion to generate the round keys.
b) Encrypt the plain text using S-AES. Show the steps for:
- AddRoundKey - SubNibble - ShiftRows - MixColumns
c) Give the final ciphertext. Show complete calculations for each step for full marks. Use the following S-AES S-box for substitution:

```
nibble  S-box(nibble)  nibble  S-box(nibble)
0000    1001           1000    0110
0001    0100           1001    0010
0010    1010           1010    0000
0011    1011           1011    0011
0100    1101           1100    1100
0101    0001           1101    1110
0110    1000           1110    1111
0111    0101           1111    0111
```

Use the standard S-AES MixColumns matrix:
```
[ [1 4]
[4 1] ]
RCON1: 10000000
RCON2: 00110000
modulo irreducible polynomial:
m(x)=x⁴+x+1
```

Topic: S-AES | Needs review: no

[Original scan](../sem7/Information%20Security/Dr.%20Muhammad%20Amin%20%26%20Ms.%20Sanaa%20Jeehan/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Dr.%20Muhammad%20Amin%20%26%20Ms.%20Sanaa%20Jeehan%202026%20Page%2001.jpg)

[Original scan](../sem7/Information%20Security/Dr.%20Muhammad%20Amin%20%26%20Ms.%20Sanaa%20Jeehan/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Dr.%20Muhammad%20Amin%20%26%20Ms.%20Sanaa%20Jeehan%202026%20Page%2002.jpg)

[Original scan](../sem7/Information%20Security/Muhammad%20Amin%20and%20Sana%20Jehan/Sessional%201%20%28S1%29/Facebook%20Sessional%201%20Muhammad%20Amin%20and%20Sana%20Jehan%202026%20Page%2001.jpg)

[Original scan](../sem7/Information%20Security/Muhammad%20Amin%20and%20Sana%20Jehan/Sessional%201%20%28S1%29/Facebook%20Sessional%201%20Muhammad%20Amin%20and%20Sana%20Jehan%202026%20Page%2002.jpg)

## CS3002-2026-Fall-S1-AminJeehan-Q2(firstoccurrence)

CS3002 | Dr. Muhammad Amin, Ms. Sanaa Jeehan | Sessional 1 | 2026 | Question 2 (first occurrence) | Marks: 10

a) An attacker has obtained approximately 85% of the bits of a 128-bit AES key, while the remaining key bits are unknown. Discuss whether this partial knowledge allows the attacker to recover a corresponding portion of the plaintext. Support your reasoning by explaining how the AES key expansion propagates the original key into the round keys and how these round keys are used during AES encryption. [5]
b) Assume an extended ceaser cipher that uses an input alphabet of 36 characters: the 26 lowercase English letters, followed by the 10 digits (0 to 9). The general Caesar cipher takes a plaintext letter p and a key k as input and produces a ciphertext letter C as output. Give the decryption equation for this extended cipher. Declare and define each variable you use. [5]
c) What is Blum Blum Shub? [bonus]

Topic: Symmetric encryption | Needs review: no

[Original scan](../sem7/Information%20Security/Dr.%20Muhammad%20Amin%20%26%20Ms.%20Sanaa%20Jeehan/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Dr.%20Muhammad%20Amin%20%26%20Ms.%20Sanaa%20Jeehan%202026%20Page%2001.jpg)

[Original scan](../sem7/Information%20Security/Muhammad%20Amin%20and%20Sana%20Jehan/Sessional%201%20%28S1%29/Facebook%20Sessional%201%20Muhammad%20Amin%20and%20Sana%20Jehan%202026%20Page%2001.jpg)

## CS3004-2022-Final-Taimoor-Q3

CS3004 | M. Taimoor Khan | Final | 2022 | Question 3 | Marks: 20

Answer the following about GRASP patterns.
(a) What would be the impact of creator patterns on cohesion and coupling.
(b) What is information expert in assigning responsibilities.
(c) Differentiate between centralized and decentralized controller.
(d) What is the role of Utility or technical layer classes.

Topic: Architecture and design patterns | Needs review: no

[Original scan](../sem7/Software%20Design%20and%20Analysis/M.%20Taimoor%20Khan/Finals/Final%20M.%20Taimoor%20Khan%202022%20Page%2001.jpg)

## CS3004-2019-Final-TaimoorKhan-Q1

CS3004 | Taimoor Khan | Final | 2019 | Question 1 | Marks: 20

Draw domain model and class diagram for the following scenario. [10 + 10 Marks]

A hockey league is made up of at least four hockey teams. Each hockey team is composed of six to twelve players. One player captains the team. A team has a number and a record. Players have a number and a position. Hockey teams play games against each other. Each game has a score and location. Teams are sometimes lead by a coach. A coach has a level of accreditation and a number of years of experience. One coach can couch multiple teams. Coaches and players have names and addresses.

Topic: Domain and class modelling | Needs review: no

[Original scan](../sem7/Software%20Design%20and%20Analysis/Taimoor%20Khan/Finals/Final%20Taimoor%20Khan%202019%20Page%2001.jpg)

## CS3004-2019-Sessional1-TaimoorKhan-Q2

CS3004 | Taimoor Khan | Sessional 1 | 2019 | Question 2 | Marks: 5

Scenario: In order to publish a story book, the writer drafts a story that is reviewed by the proofreader. Then the editor suggest changes to the story. The changes are incorporated by the writer. The revisions may undergo multiple cycles. Finally, the editor proceeds with the publication process.

Identify entities and their attributes from the above scenario.

Topic: Domain modelling | Needs review: no

[Original scan](../sem7/Software%20Design%20and%20Analysis/Taimoor%20Khan/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Taimoor%20Khan%202019%20Page%2001.jpg)

## CS3004-2019-Final-TaimoorKhan-Q5

CS3004 | Taimoor Khan | Final | 2019 | Question 5 | Marks: 25

Briefly answer the following. [5 + 5 + 5 + 5 + 5 Marks]
(a) Considering GRASP patterns, what is the impact of information expert on cohesion and coupling.
(b) What classes can create objects of other classes following the creator pattern.
(c) Differentiate between the types of requirements.
(d) Differentiate between strict and relaxed layered logical architecture of a software.
(e) What are the advantages of agile process models.

Topic: GRASP, requirements and architecture | Needs review: no

[Original scan](../sem7/Software%20Design%20and%20Analysis/Taimoor%20Khan/Finals/Final%20Taimoor%20Khan%202019%20Page%2001.jpg)

## CS3004-2019-Sessional2-TaimoorKhan-Q1

CS3004 | Taimoor Khan | Sessional 2 | 2019 | Question 1 | Marks: 15

Briefly answer the following. [5 + 5 + 5 Marks]
(a) What is the objective of having an inception phase.
(b) Which practices are to avoid while at inception phase.
(c) Reason how the elaboration phase of RUP is different from Requirements gathering phase of the waterfall model.

Topic: RUP process phases | Needs review: no

[Original scan](../sem7/Software%20Design%20and%20Analysis/Taimoor%20Khan/Sessional2/Sessional%202%20Taimoor%20Khan%202019%20Page%2001.jpg)

## CS3004-2022-Final-Taimoor-Q1

CS3004 | M. Taimoor Khan | Final | 2022 | Question 1 | Marks: 30

Explain the following in no more than three sentences.
(a) Agile manifesto.
(b) Role of UML in OOAD.
(c) Differentiate between integration testing and acceptance testing.
(d) Differentiate between milestone and artifact.
(e) What information is captured by operation contracts.
(f) Differentiate between strict and relaxed layered architecture.

Topic: Requirements and software process | Needs review: no

[Original scan](../sem7/Software%20Design%20and%20Analysis/M.%20Taimoor%20Khan/Finals/Final%20M.%20Taimoor%20Khan%202022%20Page%2001.jpg)

## CS3004-2022-Final-Taimoor-Q2

CS3004 | M. Taimoor Khan | Final | 2022 | Question 2 | Marks: 20

Answer the following about software process models.
(a) Between an iterative and an incremental process model, which one is better and why.
(b) What specific type of applications suit the build and fix model better.
(c) What is different in Rational Unified Process model as compared to other agile process models.
(d) Mention at least two advantages of maintaining a traceability matrix during software development process.

Topic: Requirements and software process | Needs review: no

[Original scan](../sem7/Software%20Design%20and%20Analysis/M.%20Taimoor%20Khan/Finals/Final%20M.%20Taimoor%20Khan%202022%20Page%2001.jpg)

## CS3004-2019-Final-TaimoorKhan-Q4

CS3004 | Taimoor Khan | Final | 2019 | Question 4 | Marks: 20

Draw sequence diagram for the following scenario. Draw partitioned activity diagram as well. [10 + 10 Marks]

Promotion is being offered on items that are relatively steady in sale. The items on promotion have their prices cut down by a given percentage when purchased in bulk. The system should check whether the items purchased are on promotion and is more than the quantity required for promotion, the amount is deducted by the given percentage to lower the price. Other items are sold normally.
Note: Possible classes can be Item, Sale, Promotion.

Topic: Sequence and activity diagrams | Needs review: no

[Original scan](../sem7/Software%20Design%20and%20Analysis/Taimoor%20Khan/Finals/Final%20Taimoor%20Khan%202019%20Page%2001.jpg)

## CS3004-2019-Sessional1-TaimoorKhan-Q3

CS3004 | Taimoor Khan | Sessional 1 | 2019 | Question 3 | Marks: 10

What are the specific properties of Rational Unified Process Model that distinguish it from other agile process models like Extreme programming. What are the RUP recommendations for the umbrella activities.

Topic: Software process models | Needs review: yes

[Original scan](../sem7/Software%20Design%20and%20Analysis/Taimoor%20Khan/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Taimoor%20Khan%202019%20Page%2001.jpg)

## CS3004-2019-Sessional1-TaimoorKhan-Q4

CS3004 | Taimoor Khan | Sessional 1 | 2019 | Question 4 | Marks: 5

Which problem of waterfall model is addressed by rapid prototyping model.

Topic: Software process models | Needs review: no

[Original scan](../sem7/Software%20Design%20and%20Analysis/Taimoor%20Khan/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Taimoor%20Khan%202019%20Page%2001.jpg)

## CS3004-2019-Final-TaimoorKhan-Q2

CS3004 | Taimoor Khan | Final | 2019 | Question 2 | Marks: 25

Draw system sequence diagram for the following scenario. Write operation contracts and draw operation contract diagram for the system event ‘selecting ingredients’. [10 + 5 + 10 Marks]

This cooking App will advise the recipe of cooking food, but, not tell you the ingredients. In fact, it will first ask the users about the available ingredients and will come up with a dish that can be made with those ingredients on its own, so that the user won’t have to rush for other additives.

Topic: System sequence diagrams and contracts | Needs review: no

[Original scan](../sem7/Software%20Design%20and%20Analysis/Taimoor%20Khan/Finals/Final%20Taimoor%20Khan%202019%20Page%2001.jpg)

## CS3004-2022-Final-Taimoor-Q4

CS3004 | M. Taimoor Khan | Final | 2022 | Question 4 | Marks: 10

Identify sections of the detailed use case to which each of the following statement belongs.
(a) The price cannot be calculated in rupees
(b) Users from Pakistan are considered
(c) If price not mentioned email operator
(d) Total price
(e) Operator

Topic: UML and system modeling | Needs review: no

[Original scan](../sem7/Software%20Design%20and%20Analysis/M.%20Taimoor%20Khan/Finals/Final%20M.%20Taimoor%20Khan%202022%20Page%2001.jpg)

## CS3004-2022-Final-Taimoor-Q5

CS3004 | M. Taimoor Khan | Final | 2022 | Question 5 | Marks: 30

Read the following description carefully and draw the following diagrams.
(a) Use case diagrams (one or more as required)
(b) System sequence diagrams (one or more as required)
(c) domain model

The ATM will service one customer at a time. A customer will be required to insert an ATM card and enter a personal identification number (PIN) - both of which will be sent to the bank for validation as part of each transaction. The customer will then be able to perform one or more transactions. The card will be retained in the machine until the customer indicates that he/she desires no further transactions, at which point it will be returned.

The ATM must be able to provide the following services to the customer:
1. A customer must be able to make a cash withdrawal from any suitable account linked to the card, in multiples of Rs500.00. Approval must be obtained from the bank before cash is dispensed.
2. A customer must be able to make a deposit to any account linked to the card, consisting of cash and/or checks in an envelope. The customer will enter the amount of the deposit into the ATM, subject to manual verification when the envelope is removed from the machine by an operator. Approval must be obtained from the bank before physically accepting the envelope.
3. A customer must be able to make a transfer of money between any two accounts linked to the card.
4. A customer must be able to make a balance inquiry of any account linked to the card.

A customer must be able to abort a transaction in progress by pressing the Cancel key instead of responding to a request from the machine. The ATM will communicate each transaction to the bank and obtain verification that it was allowed by the bank. Ordinarily, a transaction will be considered complete by the bank once it has been approved. In the case of a deposit, a second message will be sent to the bank indicating that the customer has deposited the envelope. (If the customer fails to deposit the envelope within the timeout period, or presses cancel instead, no second message will be sent to the bank and the deposit will not be credited to the customer.)

If the bank determines that the customer’s PIN is invalid, the customer will be required to re-enter the PIN before a transaction can proceed. If the customer is unable to successfully enter the PIN after three tries, the card will be permanently retained by the machine, and the customer will have to contact the bank to get it back.

If a transaction fails for any reason other than an invalid PIN, the ATM will display an explanation of the problem, and will then ask the customer whether he/she wants to do another transaction.

The ATM will provide the customer with a printed receipt for each successful transaction, showing the date, time, machine location, type of transaction, account(s), amount, and ending and available balance(s) of the affected account ("to" account for transfers).

The ATM will have a key-operated switch that will allow an operator to start and stop the servicing of customers. After turning the switch to the "on" position, the operator will be required to verify and enter the total cash on hand. The machine can only be turned off when it is not servicing a customer. When the switch is moved to the "off" position, the machine will shut down, so that the operator may remove deposit envelopes and reload the machine with cash, blank receipts, etc.

The ATM will also maintain an internal log of transactions to facilitate resolving ambiguities arising from a hardware failure in the middle of a transaction. Entries will be made in the log when the ATM is started up and shut down, for each message sent to the Bank (along with the response back, if one is expected), for the dispensing of cash, and for the receiving of an envelope. Log entries may contain card numbers and dollar amounts, but for security will never contain a PIN.

Note: Bank is system actor for the ATM machine.

Topic: UML and system modeling | Needs review: yes

[Original scan](../sem7/Software%20Design%20and%20Analysis/M.%20Taimoor%20Khan/Finals/Final%20M.%20Taimoor%20Khan%202022%20Page%2001.jpg)

[Original scan](../sem7/Software%20Design%20and%20Analysis/M.%20Taimoor%20Khan/Finals/Final%20M.%20Taimoor%20Khan%202022%20Page%2002.jpg)

## CS3004-2019-Final-TaimoorKhan-Q3

CS3004 | Taimoor Khan | Final | 2019 | Question 3 | Marks: 10

Draw use case diagram having all requirements and the associated actors. [10 Marks]

Find a tutor in your locality App helps to find tutors in a given city. Within a city the tutors may be searched for specific skills and experience. A list of relevant tutors is returned. Students can visit tutor profiles and read their reviews. A student can request for the services of a tutor mentioning location and timing. The tutor may accept, reject or respond with a query. Students are allowed to review tutors after completing the course from them.

Topic: Use case diagrams | Needs review: no

[Original scan](../sem7/Software%20Design%20and%20Analysis/Taimoor%20Khan/Finals/Final%20Taimoor%20Khan%202019%20Page%2001.jpg)

## CS3004-2019-Sessional2-TaimoorKhan-Q2

CS3004 | Taimoor Khan | Sessional 2 | 2019 | Question 2 | Marks: 15

Draw the following diagrams for the given scenario. [5 + 5 + 5 Marks]
(a) Use case diagram
(b) Activity diagram
(c) Domain model

The eChat system should allow logged in users to send messages to each other which requires the sender to know the userID of the receiver. Sharing files need to pass the size constraint and require approval from admin. The message time of both the sender and receiver’s location is shown, where the time information is received from a third-party software by providing the location.

Topic: Use case, activity and domain modelling | Needs review: no

[Original scan](../sem7/Software%20Design%20and%20Analysis/Taimoor%20Khan/Sessional2/Sessional%202%20Taimoor%20Khan%202019%20Page%2001.jpg)

## CS3004-2019-Sessional1-TaimoorKhan-Q1

CS3004 | Taimoor Khan | Sessional 1 | 2019 | Question 1 | Marks: 10

Scenario: In order to publish a story book, the writer drafts a story that is reviewed by the proofreader. Then the editor suggest changes to the story. The changes are incorporated by the writer. The revisions may undergo multiple cycles. Finally, the editor proceeds with the publication process.

Write Use case for publishing a story book using the above scenario. It should have the following information: Title; Primary actor; Secondary actor(s); Stakeholders; Precondition; Main success scenario; Post-condition.

Topic: Use cases | Needs review: no

[Original scan](../sem7/Software%20Design%20and%20Analysis/Taimoor%20Khan/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Taimoor%20Khan%202019%20Page%2001.jpg)

## CS4001-2021-Spring-Final-Amin-Q1

CS4001 | Muhammad Amin | Final | 2021 | Question 1 | Marks: not legible or not stated

In context of laws, attempt the following three parts:
a) Distinguish between criminal and civil laws
b) Discuss one ethical issue related to criminal law
c) Give an example each from the field of IT and software engineering where criminal law and civil law can be applied.

Topic: Civil and criminal law | Needs review: no

Identical wording across 2 records.

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Spring%202021%20Page%2001.jpg)

## CS4001-2021-Fall-Final-Amin-Q1

CS4001 | Muhammad Amin | Final | 2021 | Question 1 | Marks: not legible or not stated

In context of laws, attempt the following three parts:
a) Distinguish between criminal and civil laws
b) Discuss one ethical issue related to criminal law
c) Give an example each from the field of IT and software engineering where criminal law and civil law can be applied.

Topic: Civil and criminal law | Needs review: no

Identical wording across 2 records.

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Fall%202021%20%28Jan%202022%29%20Page%2001.jpg)

## CS4001-2026-Fall-S1-Shahzeb-Q3

CS4001 | Mr. Shahzeb Khan | Sessional 1 | 2026 | Question 3 | Marks: 5

A disgruntled former employee of an e-commerce platform uses stolen credentials to access the company's servers and delete crucial financial databases. The state, via the Federal Investigation Agency (FIA), steps in to prosecute the employee under the Electronic Transactions Act (2002) for criminal access to data and system damage.
Classify this legal case as either Criminal Law or Civil Law. Furthermore, explain who holds the "burden of proof" in this specific scenario and what standard they must demonstrate in court.

Topic: Civil and criminal law | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Shahzeb%20Khan/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Shahzeb%20Khan%202026%20Page%2001.jpg)

[Original scan](../sem7/Professional%20Practices%20in%20IT/Shahzeb%20Khan/Sessional%201%20%28S1%29/Facebook%20Sessional%201%20Shahzeb%20Khan%202026%20Page%2001.jpg)

## CS4001-2021-Spring-Final-Amin-Q6

CS4001 | Muhammad Amin | Final | 2021 | Question 6 | Marks: not legible or not stated

In context of company finances, attempt the following, but make sure to give technically sound answers:
a) Distinguish in detail between short-term loans and long-term loans.
b) Distinguish in detail between soft-loans and grants.
c) Define the concept of security in context of loans.

Topic: Company finances | Needs review: no

Identical wording across 2 records.

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Spring%202021%20Page%2002.jpg)

## CS4001-2021-Fall-Final-Amin-Q6

CS4001 | Muhammad Amin | Final | 2021 | Question 6 | Marks: not legible or not stated

In context of company finances, attempt the following, but make sure to give technically sound answers:
a) Distinguish in detail between short-term loans and long-term loans.
b) Distinguish in detail between soft-loans and grants.
c) Define the concept of security in context of loans.

Topic: Company finances | Needs review: no

Identical wording across 2 records.

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Fall%202021%20%28Jan%202022%29%20Page%2002.jpg)

## CS4001-2021-Spring-Final-Amin-Q3

CS4001 | Muhammad Amin | Final | 2021 | Question 3 | Marks: not legible or not stated

When registering a limited company, what are the purposes of the two documents “Article of Association” and “Memorandum of Association”. What kind of information is required in both these documents?

Topic: Company registration | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Spring%202021%20Page%2001.jpg)

## CS4001-2021-Spring-Final-Amin-Q7

CS4001 | Muhammad Amin | Final | 2021 | Question 7 | Marks: not legible or not stated

Attempt the following:
a) Draw and describe the conceptual framework for computer ethics.
b) Identify one computer related ethical issue and draw it’s boundaries on the framework in part (a) of this question. Justify the boundary using a small argument. Note: You can use the same diagram for both part (a) and (b).
c) Give an example of how this conceptual framework is being re-ontologized.

Topic: Computer ethics | Needs review: no

Identical wording across 2 records.

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Spring%202021%20Page%2002.jpg)

## CS4001-2021-Fall-Final-Amin-Q7

CS4001 | Muhammad Amin | Final | 2021 | Question 7 | Marks: not legible or not stated

Attempt the following:
a) Draw and describe the conceptual framework for computer ethics.
b) Identify one computer related ethical issue and draw it’s boundaries on the framework in part (a) of this question. Justify the boundary using a small argument. Note: You can use the same diagram for both part (a) and (b).
c) Give an example of how this conceptual framework is being re-ontologized.

Topic: Computer ethics | Needs review: no

Identical wording across 2 records.

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Fall%202021%20%28Jan%202022%29%20Page%2002.jpg)

## CS4001-2021-Fall-Final-Amin-Q8

CS4001 | Muhammad Amin | Final | 2021 | Question 8 | Marks: not legible or not stated

Discuss ethical issues related to search engines & e-Democracy.

Topic: Computer ethics | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Fall%202021%20%28Jan%202022%29%20Page%2002.jpg)

## CS4001-2021-Spring-Final-Amin-Q9

CS4001 | Muhammad Amin | Final | 2021 | Question 9 | Marks: not legible or not stated

Identify and briefly discuss four reasons why computer security incidents have become more prevalent?

Topic: Computer security and society | Needs review: no

Identical wording across 2 records.

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Spring%202021%20Page%2002.jpg)

## CS4001-2023-Final-ShahzebKhan-Q4

CS4001 | Shahzeb Khan | Final | 2023 | Question 4 | Marks: not legible or not stated

Identify and briefly discuss four reasons why computer security incidents have become more prevalent?

Topic: Computer security and society | Needs review: no

Identical wording across 2 records.

[Original scan](../sem7/Professional%20Practices%20in%20IT/Shahzeb%20Khan/Finals/Final%20Shahzeb%20Khan%202023%20Page%2001.jpg)

## CS4001-2022-Final-MuhammadAmin-Q9

CS4001 | Muhammad Amin | Final | 2022 | Question 9 | Marks: not legible or not stated

Elaborate the nomenclature of STuxnet Bot. State ethical issue related to it?

Topic: Computing ethics | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Spring%202022%20Page%2002.jpg)

## CS4001-2025-Fall-S2-AminShahzeb-Q2

CS4001 | Dr. Muhammad Amin, Mr. Shahzeb | Sessional 2 | 2025 | Question 2 | Marks: 15

a) State the Tradeoff between copyrights © and copyleft 🄯 with help of an example.
b) Distinguish in detail between Plagiarism and Conflict of Interest.
c) What is leverage? Define its role and relationship to shareholders?

Topic: Copyright and professional ethics | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Dr.%20Muhammad%20Amin%20%26%20Mr.%20Shahzeb%20Khan/Sessional2/Sessional%202%20Dr.%20Muhammad%20Amin%20%26%20Mr.%20Shahzeb%20Khan%202025%20Page%2002.jpg)

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin%20and%20Shahzeb%20Khan/Sessional2/Facebook%20Sessional2%20Muhammad%20Amin%20and%20Shahzeb%20Khan%202025%20Page%2002.jpg)

## CS4001-2021-Spring-Final-Amin-Q10

CS4001 | Muhammad Amin | Final | 2021 | Question 10 | Marks: not legible or not stated

Discuss salient features of the DMCA and the reasons why it has created some controversy in the United States. Can the same controversy be observed in the amendment made in 2000 to Pakistan’s copyright ordinance? If so, how?

Topic: Copyright law | Needs review: no

Identical wording across 2 records.

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Spring%202021%20Page%2002.jpg)

## CS4001-2023-Final-ShahzebKhan-Q5

CS4001 | Shahzeb Khan | Final | 2023 | Question 5 | Marks: not legible or not stated

Discuss salient features of the DMCA and the reasons why it has created some controversy in the United States. Can the same controversy be observed in the amendment made in 2000 to Pakistan’s copyright ordinance? If so, how?

Topic: Copyright law | Needs review: no

Identical wording across 2 records.

[Original scan](../sem7/Professional%20Practices%20in%20IT/Shahzeb%20Khan/Finals/Final%20Shahzeb%20Khan%202023%20Page%2001.jpg)

## CS4001-2025-Sessional1-Amin-Q2

CS4001 | Muhammad Amin | Sessional 1 | 2025 | Question 2 | Marks: 10

Answer the following:
(a) Define Pareto’s Principle and illustrate it with a real-world example.
(b) Differentiate between passive consumption (lurking) on social media and actively creating original content. Provide an example for each.

Topic: Digital conduct and communication | Needs review: yes

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Sessional%201%20%28S1%29/Sessional%201%20Amin%20Fall%202025%20screenshot.jpg)

## CS4001-2021-Fall-Final-Amin-Q10

CS4001 | Muhammad Amin | Final | 2021 | Question 10 | Marks: not legible or not stated

a) Discuss how DRM can be applied through license-servers.
b) Discuss how DRM can be applied through trusted computing.

Topic: Digital rights management | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Fall%202021%20%28Jan%202022%29%20Page%2002.jpg)

## CS4001-2023-Final-ShahzebKhan-Q6

CS4001 | Shahzeb Khan | Final | 2023 | Question 6 | Marks: not legible or not stated

Hint: This question pertains to DRM.
(A) What is DRM and the controversy surrounding it?
(B) Give examples of how it can be applied to software, documents, and multimedia.
(C) Discuss how DRM can be applied through license-servers.
(D) Discuss how DRM can be applied through trusted computing.

Topic: Digital rights management | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Shahzeb%20Khan/Finals/Final%20Shahzeb%20Khan%202023%20Page%2001.jpg)

## CS4001-2017-Spring-S1-Amin-Q1

CS4001 | Muhammad Amin | Sessional 1 | 2017 | Question 1 | Marks: not legible or not stated

[Case Study] Is There a Place for Ethics in IT?

On March 15, 2005, Michael Schrage published an article in CIO magazine entitled “Ethics, Schematics,” which stirred up a great deal of controversy in the IT community. In the article, Schrage proposed that CIOs (chief information officers) “should stop trying to do the ‘right thing’ when implementing IT and focus instead on getting their implementations right.” Schrage argued that ethics had become a buzzword, just like quality in the 1980s; he asserted that the demand for ethical behavior interferes with business efficiency.

In the article, Schrage provided a few scenarios to back up his opinion. In one such example, a company is developing a customer relationship management (CRM) system, and the staff is working very hard to meet the deadline. The company plans to outsource the maintenance and support of the CRM system once it is developed, meaning that there is a good chance that two-thirds of the IT staff will be laid off. Would you disclose this information? Schrage answered, “I don’t think so.”

In another scenario, Schrage asked readers if they would consider deliberately withholding important information from their boss if they knew that its disclosure would provoke his or her immediate counterproductive intervention in an important project. Schrage said he would withhold it. Business involves competing values, he argued, and trade-offs must be made to keep business operations from becoming paralyzed.

Schrage was hit with a barrage of responses accusing him of being dishonorable, shortsighted, and lazy. Other feedback provided new perspectives on his scenarios that Schrage had not considered in his article. For example, an IT manager at Boise State University argued that doing the right thing is good for business. Not disclosing layoffs, she argued, is a trick that only works once. Remaining employees will no longer trust the company and may pursue jobs where they can feel more secure. New job applicants will think twice before joining a company with a reputation for exploiting employees. Other readers responded to that scenario by suggesting that the company could try to maintain loyalty by offering incentives for those who stayed or by providing job placement services to departing employees.

Addressing the second scenario, another reader, Dewey, suggested that not giving the boss important information could backfire on the employee: “What if your boss finds out the truth? What if you were wrong and the boss could have helped? Once your boss knows that you lied once, will he believe you the next time?” Another reader had actually worked under an unproductive, reactive, meddling boss. Based on his experience, he suggested speaking to the boss about the problem at an appropriate time and place. In addition, the reader explained that as situations arose that required him to convey important information that might elicit interference, he developed action plans and made firm presentations to his boss. The boss, the reader assured Schrage, will adapt.

Some readers argued that CIOs must consider the company’s long-term needs rather than just the current needs of a specific project. Others argued that engaging in unethical behavior, even for the best of purposes, crosses a line that eventually leads to more serious transgressions. Some readers suspected that Schrage had published the article to provoke outrage. Another reader agreed with Schrage, arguing that ethics has to “take a back seat to budgets and schedules” in a large organization. This reader explained, “At the end of the day, IT is business.”

Discussion Questions:
1. Discuss how a CIO might handle Schrage’s scenarios using the suggested process for ethical decision-making presented in this chapter.
2. Discuss the possible short-term losses and long-term gains in implementing ethical solutions for each of Schrage’s scenarios.
3. Must businesses choose between good ethics and financial benefits? Explain your answer using Schrage’s scenarios as examples.

Topic: Ethical decision-making | Needs review: yes

Identical wording across 2 records.

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Sessional%201%20%28S1%29/Sessional%201%20Amin%20Spring%202017%20Page%2001%20screenshot.jpg)

## CS4001-2021-Spring-Final-Amin-Q8

CS4001 | Muhammad Amin | Final | 2021 | Question 8 | Marks: not legible or not stated

Draw and describe the factors and processes that lead towards ethical or unethical decisions.

Topic: Ethical decision-making | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Spring%202021%20Page%2002.jpg)

## CS4001-2022-Final-MuhammadAmin-Q1

CS4001 | Muhammad Amin | Final | 2022 | Question 1 | Marks: not legible or not stated

[Case Study] Is There a Place for Ethics in IT?

On March 15, 2005, Michael Schrage published an article in CIO magazine entitled “Ethics, Schematics,” which stirred up a great deal of controversy in the IT community. In the article, Schrage proposed that CIOs (chief information officers) “should stop trying to do the ‘right thing’ when implementing IT and focus instead on getting their implementations right.” Schrage argued that ethics had become a buzzword, just like quality in the 1980s; he asserted that the demand for ethical behavior interferes with business efficiency.

In the article, Schrage provided a few scenarios to back up his opinion. In one such example, a company is developing a customer relationship management (CRM) system, and the staff is working very hard to meet the deadline. The company plans to outsource the maintenance and support of the CRM system once it is developed, meaning that there is a good chance that two-thirds of the IT staff will be laid off. Would you disclose this information? Schrage answered, “I don’t think so.”

In another scenario, Schrage asked readers if they would consider deliberately withholding important information from their boss if they knew that its disclosure would provoke his or her immediate counterproductive intervention in an important project. Schrage said he would withhold it. Business involves competing values, he argued, and trade-offs must be made to keep business operations from becoming paralyzed.

Schrage was hit with a barrage of responses accusing him of being dishonorable, shortsighted, and lazy. Other feedback provided new perspectives on his scenarios that Schrage had not considered in his article. For example, an IT manager at Boise State University argued that doing the right thing is good for business. Not disclosing layoffs, she argued, is a trick that only works once. The remaining employees will no longer trust the company and may pursue jobs where they can feel more secure. New applicants will think twice before joining a company with a reputation for exploiting employees. Other readers responded to that scenario by suggesting that the company could try to maintain loyalty by offering incentives for those who stayed or by providing job placement services to departing employees.

Addressing the second scenario, another reader, Dewey, suggested that not giving the boss important information could backfire on the employee: “What if your boss finds out the truth? What if you were wrong and the boss could have helped? Once your boss knows that you lied once, will he believe you the next time?” Another reader had worked under an unproductive, reactive, meddling boss. Based on his experience, he suggested speaking to the boss about the problem at an appropriate time and place. In addition, the reader explained that as situations arose that required him to convey important information that might elicit interference, he developed action plans and made firm presentations to his boss. The boss, the reader assured Schrage, will adapt.

Some readers argued that CIOs must consider the company’s long-term needs rather than just the current needs of a specific project. Others argued that engaging in unethical behavior, even for the best of purposes, crosses a line that eventually leads to more serious transgressions. Some readers suspected that Schrage had published the article to provoke outrage. Another reader agreed with Schrage, arguing that ethics has to “take a back seat to budgets and schedules” in a large organization. This reader explained, “At the end of the day, IT is business.”

Discussion Questions:
1. Discuss how a CIO might handle Schrage’s scenarios using the suggested process for ethical decision-making presented in this chapter.
2. Discuss the possible short-term losses and long-term gains in implementing ethical solutions for each of Schrage’s scenarios.
3. Must businesses choose between good ethics and financial benefits? Explain your answer using Schrage’s scenarios as examples.

Topic: Ethical decision-making | Needs review: yes

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Spring%202022%20Page%2001.jpg)

## CS4001-2025-Fall-S2-AminShahzeb-Q1

CS4001 | Dr. Muhammad Amin, Mr. Shahzeb | Sessional 2 | 2025 | Question 1 | Marks: 15

[Case Study] Is There a Place for Ethics in IT?

On March 15, 2005, Michael Schrage published an article in CIO magazine entitled “Ethics, Schematics,” which stirred up a great deal of controversy in the IT community. In the article, Schrage proposed that CIOs (chief information officers) “should stop trying to do the ‘right thing’ when implementing IT and focus instead on getting their implementations right.” Schrage argued that ethics had become a buzzword, just like quality in the 1980s; he asserted that the demand for ethical behavior interferes with business efficiency.

In the article, Schrage provided a few scenarios to back up his opinion. In one such example, a company is developing a customer relationship management (CRM) system, and the staff is working very hard to meet the deadline. The company plans to outsource the maintenance and support of the CRM system once it is developed, meaning that there is a good chance that two-thirds of the IT staff will be laid off. Would you disclose this information? Schrage answered, “I don’t think so.”

In another scenario, Schrage asked readers if they would consider deliberately withholding important information from their boss if they knew that its disclosure would provoke his or her immediate counterproductive intervention in an important project. Schrage said he would withhold it. Business involves competing values, he argued, and trade-offs must be made to keep business operations from becoming paralyzed.

Schrage was hit with a barrage of responses accusing him of being dishonorable, shortsighted, and lazy. Other feedback provided new perspectives on his scenarios that Schrage had not considered in his article. For example, an IT manager at Boise State University argued that doing the right thing is good for business. Not disclosing layoffs, she argued, is a trick that only works once. Remaining employees will no longer trust the company and may pursue jobs where they can feel more secure. New job applicants will think twice before joining a company with a reputation for exploiting employees. Other readers responded to that scenario by suggesting that the company could try to maintain loyalty by offering incentives for those who stayed or by providing job placement services to departing employees.

Addressing the second scenario, another reader, Dewey, suggested that not giving the boss important information could backfire on the employee: “What if your boss finds out the truth? What if you were wrong and the boss could have helped? Once your boss knows that you lied once, will he believe you the next time?” Another reader had actually worked under an unproductive, reactive, meddling boss. Based on his experience, he suggested speaking to the boss about the problem at an appropriate time and place. In addition, the reader explained that as situations arose that required him to convey important information that might elicit interference, he developed action plans and made firm presentations to his boss. The boss, the reader assured Schrage, will adapt.

Some readers argued that CIOs must consider the company’s long-term needs rather than just the current needs of a specific project. Others argued that engaging in unethical behavior, even for the best of purposes, crosses a line that eventually leads to more serious transgressions. Some readers suspected that Schrage had published the article to provoke outrage. Another reader agreed with Schrage, arguing that ethics has to “take a back seat to budgets and schedules” in a large organization. This reader explained, “At the end of the day, IT is business.”

Discussion Questions:
1. Discuss how a CIO might handle Schrage’s scenarios using the suggested process for ethical decision-making presented in this chapter.
2. Discuss the possible short-term losses and long-term gains in implementing ethical solutions for each of Schrage’s scenarios.
3. Must businesses choose between good ethics and financial benefits? Explain your answer using Schrage’s scenarios as examples.

Topic: Ethical decision-making | Needs review: yes

Identical wording across 2 records.

[Original scan](../sem7/Professional%20Practices%20in%20IT/Dr.%20Muhammad%20Amin%20%26%20Mr.%20Shahzeb%20Khan/Sessional2/Sessional%202%20Dr.%20Muhammad%20Amin%20%26%20Mr.%20Shahzeb%20Khan%202025%20Page%2001.jpg)

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin%20and%20Shahzeb%20Khan/Sessional2/Facebook%20Sessional2%20Muhammad%20Amin%20and%20Shahzeb%20Khan%202025%20Page%2001.jpg)

## CS4001-2023-Final-ShahzebKhan-Q10

CS4001 | Shahzeb Khan | Final | 2023 | Question 10 | Marks: not legible or not stated

Read through the news report given below. On the basis of this news report, prepare an essay addressing the 4-step process of ethical decision making (in the same manner as advised for your assignment).

Passage:
Twitter is a social networking service that enables its users to send and read each other’s text-based posts, known as tweets. A tweet is supposed to answer the question “What are you doing?” in 140 characters or less. Many people use Twitter as a means of staying connected to friends, relatives, and coworkers; others use it for professional networking. The service works over multiple networks with various devices in countries around the world. Messages can also be sent via cell phones through SMS. While Twitter does not release information about the number of active accounts, Nielsen Online estimated that there were 7 million unique U.S. visitors to the company’s Web site in February 2009; each visitor spent an average of about six minutes per day on the service. Twitter was created by Jack Dorsey in 2006. Twitter has had some problems related to its rapid growth. The service experienced almost three and a half days of downtime during 2008, resulting from traffic overload. In January 2009, 33 celebrity Twitter accounts were compromised, and bogus tweets were sent from the accounts. A 2009 study by Nielsen Online estimated that more than 60 percent of Twitter users stop using the service within one month of joining.

In June 2009, Iran held its presidential election. Within hours of the polls closing, the interior ministry proclaimed that the incumbent, Mahmoud Ahmadinejad, had defeated the reformist candidate, Mir Hossein Mousavi, by a margin of over 11 million votes. Many Iranians, reasoning that it was not possible for over 39 million paper ballots to have been counted so quickly, were extremely upset; they felt that the election had been rigged in favor of Ahmadinejad. Thousands of protesters soon took to the streets of Iran to demonstrate their frustration. Twitter users in Iran soon began using the service to share commentary about the ongoing protests and to plan future rallies and protests. The tweets chronicling the events in Iran numbered in the tens of thousands and were highly subjective, unverifiable, and impossible to tie to sources. However, they provided an interesting insight into events taking place in Iran, especially after the Iranian authorities ordered foreign journalists to halt coverage of demonstrations, and reporters with temporary visas were ordered to leave the country.

Shortly after the election, the U.S. State Department contacted Twitter and asked the company to delay a scheduled software upgrade that would have cut off daytime service to Iran. “We highlighted to them that this was an important form of communication,” according to an unidentified State Department official. Throughout the period of intense protests immediately following the election, there were numerous rumors that Iranian authorities were trying to disrupt Twitter traffic. Because Internet communications in and out of Iran flow through a very small number of servers, the government could fairly easily monitor these servers and block IP addresses delivering tweets. Messages sent out via the Twitter network can be blocked in a similar fashion. (One extra point which has nothing to do with this passage is for bonus marks: write the name of the current head of CS dept. on the end of the answer sheet.) In response to the rumors, supporters outside Iran set up proxy servers to relay Twitter Internet content through unblocked network addresses. It was reported that in addition to attempting to block Twitter traffic, the Iranian government began to make use of Twitter to communicate its own message. While Twitter was not responsible for the protest movement in Iran, some observers felt that Twitter “emboldened the protesters, reinforced their conviction that they [were] not alone, and engaged populations outside Iran in an emotional, immediate way that was never possible before.”

Topic: Ethical decision-making and social media | Needs review: yes

[Original scan](../sem7/Professional%20Practices%20in%20IT/Shahzeb%20Khan/Finals/Final%20Shahzeb%20Khan%202023%20Page%2002.jpg)

## CS4001-2022-Final-MuhammadAmin-Q8

CS4001 | Muhammad Amin | Final | 2022 | Question 8 | Marks: not legible or not stated

Give a brief overview of Ghazalian Ethics?

Topic: Ethical philosophies | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Spring%202022%20Page%2002.jpg)

## CS4001-2023-Final-ShahzebKhan-Q9

CS4001 | Shahzeb Khan | Final | 2023 | Question 9 | Marks: not legible or not stated

Hint: This question pertains to ethics and moral philosophies.
(A) What are moral philosophies? Explain its different branches and how they may be applied to professional ethics?

Topic: Ethical philosophies | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Shahzeb%20Khan/Finals/Final%20Shahzeb%20Khan%202023%20Page%2002.jpg)

## CS4001-2022-Final-MuhammadAmin-Q2

CS4001 | Muhammad Amin | Final | 2022 | Question 2 | Marks: not legible or not stated

(a) State the 1% Rule.
(b) Distinguish in detail between soft loans and grants.

Topic: Finance and organizational practice | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Spring%202022%20Page%2002.jpg)

## CS4001-2023-Final-ShahzebKhan-Q7

CS4001 | Shahzeb Khan | Final | 2023 | Question 7 | Marks: not legible or not stated

Hint: This question pertains to Free and Open Source Software.
(A) What is Free Software as defined by the Free Software Foundation?
(B) Conceptualize all types of free software using a diagram and give a brief description of these types.
(C) Why is the majority of open source software launched using GPL based licenses rather than creative commons and public domain licenses?
(D) Why is there a need for different versions of GPL based licenses? Discuss with the help of specific scenarios.

Topic: Free and open source licensing | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Shahzeb%20Khan/Finals/Final%20Shahzeb%20Khan%202023%20Page%2001.jpg)

## CS4001-2017-Spring-S1-Amin-Q3

CS4001 | Muhammad Amin | Sessional 1 | 2017 | Question 3 | Marks: not legible or not stated

What are Information Agents? Define and explain their types?

Topic: Information agents | Needs review: yes

Identical wording across 2 records.

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Sessional%201%20%28S1%29/Sessional%201%20Amin%20Spring%202017%20Page%2002%20screenshot.jpg)

## CS4001-2022-Final-MuhammadAmin-Q3

CS4001 | Muhammad Amin | Final | 2022 | Question 3 | Marks: not legible or not stated

What are Information Agents? Define and explain their types?

Topic: Information agents | Needs review: no

Identical wording across 2 records.

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Spring%202022%20Page%2002.jpg)

## CS4001-2021-Fall-Final-Amin-Q9

CS4001 | Muhammad Amin | Final | 2021 | Question 9 | Marks: not legible or not stated

Explain how patents, copyrights, domain names, and trademarks can be used to protect the applications (computer programs) you develop.

Topic: Intellectual property | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Fall%202021%20%28Jan%202022%29%20Page%2002.jpg)

## CS4001-2023-Final-ShahzebKhan-Q3

CS4001 | Shahzeb Khan | Final | 2023 | Question 3 | Marks: not legible or not stated

You are a Flutter app developer.
(A) Explain how patents, copyrights, domain names, and trademarks can be used to protect the apps you develop.
(B) A rival app developer has complained that you have copied ideas from him and are infringing upon his intellectual property rights. What are the grounds on which he can take legal action against you and how can you safeguard yourself against those grounds?

Topic: Intellectual property | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Shahzeb%20Khan/Finals/Final%20Shahzeb%20Khan%202023%20Page%2001.jpg)

## CS4001-2022-Final-MuhammadAmin-Q4

CS4001 | Muhammad Amin | Final | 2022 | Question 4 | Marks: not legible or not stated

(a) Can Pareto’s Principle be applied to IT? If yes or no elaborate with an example.
(b) Broad classify the laws and state working examples of each (plaintiff etc.).

Topic: Law and professional practice | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Spring%202022%20Page%2002.jpg)

## CS4001-2022-Final-MuhammadAmin-Q6

CS4001 | Muhammad Amin | Final | 2022 | Question 6 | Marks: not legible or not stated

Compare the organization types. If you are to have a startup business, which type will you prefer, justify with logical reasoning? Moreover, how would you prepare your business plan?

Topic: Organizations and business planning | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Spring%202022%20Page%2002.jpg)

## CS4001-2021-Spring-Final-Amin-Q11

CS4001 | Muhammad Amin | Final | 2021 | Question 11 | Marks: not legible or not stated

This question pertains to laws in Pakistan.
a) What is the process of passing a bill in Pakistan?
b) Discuss why the National Cyber Security Act of 2014, and the Protection of Pakistan Ordinance of 2014 has raised concerns from some quarters who believe that privacy and freedoms guaranteed by the 1973 constitution will be compromised.

Topic: Pakistan law and privacy | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Spring%202021%20Page%2002.jpg)

## CS4001-2021-Fall-S1-Amin-Q4

CS4001 | Muhammad Amin | Sessional 1 | 2021 | Question 4 | Marks: not legible or not stated

State the legislation process for a bill to become a law in Pakistan?

Topic: Pakistan law and privacy | Needs review: no

Identical wording across 2 records.

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Muhammad%20Amin%202021%20Page%2001.jpg)

## CS4001-2022-Fall-S1-Amin-Q4

CS4001 | Muhammad Amin | Sessional 1 | 2022 | Question 4 | Marks: not legible or not stated

State the legislation process for a bill to become a law in Pakistan?

Topic: Pakistan law and privacy | Needs review: no

Identical wording across 2 records.

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Muhammad%20Amin%202022%20Page%2001.jpg)

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Sessional%201%20%28S1%29/Sessional%201%20Amin%20Fall%202022%20screenshot.jpg)

## CS4001-2023-Final-ShahzebKhan-Q8

CS4001 | Shahzeb Khan | Final | 2023 | Question 8 | Marks: not legible or not stated

Hint: This question pertains to laws in Pakistan.
(A) What is the process of passing a bill in Pakistan?
(B) Discuss why the National Cyber Security Act of 2014, and the Protection of Pakistan Ordinance of 2014 has raised concerns from some quarters who believe that privacy and freedoms guaranteed by the 1973 constitution will be compromised.

Topic: Pakistan law and privacy | Needs review: yes

[Original scan](../sem7/Professional%20Practices%20in%20IT/Shahzeb%20Khan/Finals/Final%20Shahzeb%20Khan%202023%20Page%2002.jpg)

## CS4001-2024-Spring-S1-Shahzeb-Q2

CS4001 | Mr. Shahzeb Khan | Sessional 1 | 2024 | Question 2 | Marks: 10

Why passing a law is difficult process? Explain your arguments via figures and examples

Topic: Pakistan law and privacy | Needs review: yes

[Original scan](../sem7/Professional%20Practices%20in%20IT/Shahzeb%20Khan/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Shahzeb%20Khan%202025%20Page%2001.jpg)

[Original scan](../sem7/Professional%20Practices%20in%20IT/Shahzeb%20Khan/Sessional%201%20%28S1%29/Facebook%20Sessional%201%20Shahzeb%20Khan%202024%20Page%2001.jpg)

## CS4001-2023-Final-ShahzebKhan-Q2

CS4001 | Shahzeb Khan | Final | 2023 | Question 2 | Marks: not legible or not stated

An employee working in a public organization does not like his boss. He files a claim using “Right to Information Commission” and asks for the TA/DA allowances claimed by his boss in the past 6 months. When the information is provided to him, he publishes all contents on his blog, putting tremendous public pressure on his boss. Explain the ethical dimension(s) to this incident. Was it right to provide the information to the employee? What line of action(s) can the boss take?

Topic: Privacy and information access | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Shahzeb%20Khan/Finals/Final%20Shahzeb%20Khan%202023%20Page%2001.jpg)

## CS4001-2026-Sessional2-Tahir-Q4

CS4001 | Muhammad Tahir | Sessional 2 | 2026 | Question 4 | Marks: 3

A developer writes a program that secretly collects user behavior data without their knowledge. Identify which moral rights are being violated. [3 marks]

Topic: Privacy, data and security duties | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Tahir/Sessional2/Sessional%202%20Tahir%20Spring%202026%20Page%2002%20screenshot.jpg)

## CS4001-2023-Final-ShahzebKhan-Q1

CS4001 | Shahzeb Khan | Final | 2023 | Question 1 | Marks: not legible or not stated

Hint: This question pertains to professional bodies.
(A) Give four examples of how professional bodies can contribute to professional practice in IT organizations.
(B) Professional bodies restrict some functions from the general public such that only members who are awarded professional membership can perform those functions. Give two examples of such functions.

Topic: Professional bodies | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Shahzeb%20Khan/Finals/Final%20Shahzeb%20Khan%202023%20Page%2001.jpg)

## CS4001-2024-Spring-S1-Shahzeb-Q3

CS4001 | Mr. Shahzeb Khan | Sessional 1 | 2024 | Question 3 | Marks: 5

Why not everyone is eligible to write Engr./Dr./ Adv with his name even if he/she is an expert in that field? Explain in the light of rules by Professional Bodies

Topic: Professional bodies | Needs review: yes

[Original scan](../sem7/Professional%20Practices%20in%20IT/Shahzeb%20Khan/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Shahzeb%20Khan%202025%20Page%2001.jpg)

[Original scan](../sem7/Professional%20Practices%20in%20IT/Shahzeb%20Khan/Sessional%201%20%28S1%29/Facebook%20Sessional%201%20Shahzeb%20Khan%202024%20Page%2001.jpg)

## CS4001-2026-Fall-S1-Shahzeb-Q1

CS4001 | Mr. Shahzeb Khan | Sessional 1 | 2026 | Question 1 | Marks: 5

A group of three fresh computer science graduates none of whom are registered with the Pakistan Engineering Council (PEC) decide to register a new startup software development firm called "Apex Software Engineering Solutions." They plan to bid on foreign software projects and local government IT contracts.
According to the regulations set by the Pakistan Engineering Council (PEC), identify two legal violations this startup is committing regarding their company name and structure. What requirements must they meet to legally use that name?

Topic: Professional bodies | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Shahzeb%20Khan/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Shahzeb%20Khan%202026%20Page%2001.jpg)

[Original scan](../sem7/Professional%20Practices%20in%20IT/Shahzeb%20Khan/Sessional%201%20%28S1%29/Facebook%20Sessional%201%20Shahzeb%20Khan%202026%20Page%2001.jpg)

## CS4001-2021-Spring-Final-Amin-Q4

CS4001 | Muhammad Amin | Final | 2021 | Question 4 | Marks: not legible or not stated

Attempt the following two scenario based questions related to “good faith/will”:
a) A technology based company provides web-based email facility to the general public. In order to generate alternate sources of revenue, the company is pushing towards starting targeted advertising based on the content of email messages. You are working as a marketing director in the company. What options will you consider?
b) Your old college roommate and best friend recently completed a 3 year project related job at an IT company. Since he is now jobless, he has asked you to help him get a position in the IT organization where you work as director operations. You can make use of a trusted and experienced programmer in your team so decide to help him. You have already offered to review his CV and promised to make sure that it gets to the director HR. In addition, you have also promised to put in a positive recommendation for him but made it clear that you will not take part in any decision making concerning his appointment. Later, as you read the CV, it is obvious that your friend has greatly exaggerated his accomplishments at his former place of work and even added some CISCO certifications that you are sure he has never earned. What options will you consider?

Topic: Professional ethics and conduct | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Spring%202021%20Page%2001.jpg)

## CS4001-2021-Fall-Final-Amin-Q4

CS4001 | Muhammad Amin | Final | 2021 | Question 4 | Marks: not legible or not stated

Attempt the following two scenario based questions related to “good faith”:
a) A technology based company provides web-based email facility to the general public. In order to generate alternate sources of revenue, the company is pushing towards starting targeted advertising based on the content of email messages. You are working as a marketing director in the company. What options will you consider?
b) Your old college roommate and best friend recently completed a 3 year project related job at an IT company. Since he is now jobless, he has asked you to help him get a position in the IT organization where you work as director operations. You can make use of a trusted and experienced programmer in your team so decide to help him. You have already offered to review his CV and promised to make sure that it gets to the director HR. In addition, you have also promised to put in a positive recommendation for him but made it clear that you will not take part in any decision making concerning his appointment. Later, as you read the CV, it is obvious that your friend has greatly exaggerated his accomplishments at his former place of work and even added some CISCO certifications that you are sure he has never earned. What options will you consider?

Topic: Professional ethics and conduct | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Fall%202021%20%28Jan%202022%29%20Page%2001.jpg)

## CS4001-2024-Sessional2-Amin-Q1

CS4001 | Muhammad Amin | Sessional 2 | 2024 | Question 1 | Marks: 10

Describe “conflict of interest” in the context of a board director and provide a solution for that.

Topic: Professional ethics and conduct | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Sessional2/Sessional%202%20Muhammad%20Amin%20Fall%202024%20Page%2001%20screenshot.jpg)

## CS4001-2024-Sessional2-Amin-Q2

CS4001 | Muhammad Amin | Sessional 2 | 2024 | Question 2 | Marks: 10

Explain:
(a) Imagine you are a director in a tech company, and a close relative’s company has been shortlisted as a supplier. Discuss the steps you will take to handle this situation ethically. Outline the potential consequences if you choose not to declare this conflict of interest.
(b) As a director, you are approached by a third party interested in purchasing proprietary software solutions from your company. They offer an incentive for your personal involvement. Describe how you would respond to this offer, considering ethical obligations and possible repercussions on your reputation and the company’s integrity.

Topic: Professional ethics and conduct | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Sessional2/Sessional%202%20Muhammad%20Amin%20Fall%202024%20Page%2001%20screenshot.jpg)

## CS4001-2024-Sessional2-Amin-Q4

CS4001 | Muhammad Amin | Sessional 2 | 2024 | Question 4 | Marks: 10

Scenario: A pharmaceutical company’s sales reps offer medical professionals branded gifts to encourage product prescriptions.
Question: Analyze where the line is drawn between gifts and bribes in this context. Develop guidelines for ethically permissible promotional activities.

Topic: Professional ethics and conduct | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Sessional2/Sessional%202%20Muhammad%20Amin%20Fall%202024%20Page%2001%20screenshot.jpg)

## CS4001-2025-Sessional1-Amin-Q3

CS4001 | Muhammad Amin | Sessional 1 | 2025 | Question 3 | Marks: 10

Solve the case study:
Case Study: Ethical Dilemma in Academic Cybersecurity Research
[student], a final-year Computer Science student specializing in cybersecurity, decides to explore the security of IoT devices as part of his research project. To demonstrate practical skills, [student] develops a scanning tool to identify common vulnerabilities in smart home devices. During testing, the tool detects unpatched firmware issues in several commercially available devices. [student] includes these findings in his academic report. However, one IoT company detects unusual scanning activity and traces it to [student]’s university network. Concerned about the potential risk to users, the company files a formal complaint with the university.
Roles:
1. Company: Argues that [student]’s scanning activity violated security protocols and posed potential harm to their customers.
2. [student]: Claims the research was purely academic, no harm was done, and the vulnerabilities were reported responsibly in a project report.
3. Professor: Appreciates [student]’s technical skill but acknowledges that ethical guidance on responsible disclosure was insufficient.
4. University Administration: Emphasizes that permission should be obtained and that ethical hacking guidelines should have been followed; recommends disciplinary action to educate students on legal and ethical research practices.
Questions:
(a) Identify the ethical issues [student] encountered. How could these have been mitigated?
(b) Analyze the perspectives of the company, [student], the professor, and the university administration. How do their viewpoints differ and why?
(c) Explain the importance of obtaining prior authorization before testing the security of commercial devices.
(d) Should the university impose disciplinary action? If yes, what form would be appropriate and educational?

Topic: Professional ethics and conduct | Needs review: yes

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Sessional%201%20%28S1%29/Sessional%201%20Amin%20Fall%202025%20screenshot.jpg)

## CS4001-2026-Sessional2-Tahir-Q1

CS4001 | Muhammad Tahir | Sessional 2 | 2026 | Question 1 | Marks: 10

A software company is preparing to release a new mobile banking application. During the final testing phase, the QA testing team discovers a critical security vulnerability that could allow attackers to access customer account information.
The development manager realizes that fixing the issue will delay the release by two weeks, which may cause the company to lose an important contract with a major bank. The manager considers two options:
(a) Release the product immediately and fix the issue in a later update.
(b) Delay the release, fix the vulnerability, and risk losing the contract.
After evaluating the situation, the manager decides to delay the release and fix the security vulnerability, even though the company may suffer financial loss.
Using Act Utilitarianism, evaluate whether the manager’s decision is morally right or wrong. Justify your answer by identifying the benefits and harms. [4 + 4 + 2 = 10 marks]

Topic: Professional ethics and conduct | Needs review: yes

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Tahir/Sessional2/Sessional%202%20Tahir%20Spring%202026%20Page%2001%20screenshot.jpg)

## CS4001-2026-Sessional2-Tahir-Q2

CS4001 | Muhammad Tahir | Sessional 2 | 2026 | Question 2 | Marks: 10

A software developer discovers a security vulnerability in a company’s application that may expose user data. The manager tells the developer to ignore the issue because fixing it will delay the product release.
Using Kantian ethics, evaluate whether the developer should report the vulnerability. [2 + 4 + 4 = 10 marks]

Topic: Professional ethics and conduct | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Tahir/Sessional2/Sessional%202%20Tahir%20Spring%202026%20Page%2001%20screenshot.jpg)

## CS4001-2026-Sessional2-Tahir-Q3

CS4001 | Muhammad Tahir | Sessional 2 | 2026 | Question 3 | Marks: 10

A system administrator releases a worm that removes malware from infected computers but also accesses users’ systems without permission.
Evaluate this action using Rule Utilitarianism. [2 + 4 + 4 = 10 marks]

Topic: Professional ethics and conduct | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Tahir/Sessional2/Sessional%202%20Tahir%20Spring%202026%20Page%2001%20screenshot.jpg)

## CS4001-2026-Sessional2-Tahir-Q5

CS4001 | Muhammad Tahir | Sessional 2 | 2026 | Question 5 | Marks: 7

A tech company wrongly fires an employee due to a false accusation. After two years, the error is discovered. The employee lost income and reputation.
How should the company respond under the following:
(a) Retributive Justice [2 marks]
(b) Compensatory Justice [2 marks]
In case the company must choose any one of these but not both, which one is more important and why? [3 marks]

Topic: Professional ethics and conduct | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Tahir/Sessional2/Sessional%202%20Tahir%20Spring%202026%20Page%2002%20screenshot.jpg)

## CS4001-2022-Final-MuhammadAmin-Q7

CS4001 | Muhammad Amin | Final | 2022 | Question 7 | Marks: not legible or not stated

Directors must act in good faith for the benefit of the company. With this notion, solve the following case study:

You are a director of a company who is about to make a contract with a supplier. The supplier is related to you or is your friend. The supplier has already been shortlisted to be amongst the best and most reasonable of other suppliers.
Option A: You tell the company that the supplier is your friend/relative and hence cannot be selected.
Option B: You keep quiet because the supplier is qualified to get the contract and it will not be fair to deny them the contract because they are related to you.
Option C: ... any ideas...?

You are a director of a company that writes software. Someone approaches you to have some very small software written.
Option A: You realize you can write software in your spare time so your employees can do other important stuff for the company.
Option B: You put the small software in the pipeline for your employees to complete just like any other project.
Option C: ... any ideas...?

Topic: Professional ethics and conflicts of interest | Needs review: yes

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Spring%202022%20Page%2002.jpg)

## CS4001-2021-Spring-Final-Amin-Q2

CS4001 | Muhammad Amin | Final | 2021 | Question 2 | Marks: not legible or not stated

Discuss some procedures and elements which help in making an individual a “professional”.

Topic: Professionalism | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Spring%202021%20Page%2001.jpg)

## CS4001-2021-Spring-Final-Amin-Q5

CS4001 | Muhammad Amin | Final | 2021 | Question 5 | Marks: not legible or not stated

Software Engineering is an “Engineering” discipline. Why is there resistance to this claim? Are there any reasons to justify it?

Topic: Professionalism | Needs review: no

Identical wording across 2 records.

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Spring%202021%20Page%2001.jpg)

## CS4001-2021-Fall-Final-Amin-Q5

CS4001 | Muhammad Amin | Final | 2021 | Question 5 | Marks: not legible or not stated

Software Engineering is an “Engineering” discipline. Why is there resistance to this claim? Are there any reasons to justify it?

Topic: Professionalism | Needs review: no

Identical wording across 2 records.

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Fall%202021%20%28Jan%202022%29%20Page%2002.jpg)

## CS4001-2021-Fall-S1-Amin-Q1

CS4001 | Muhammad Amin | Sessional 1 | 2021 | Question 1 | Marks: not legible or not stated

Explain the effect of social stratification on professions and carrier selection.

Topic: Professionalism | Needs review: no

Identical wording across 2 records.

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Muhammad%20Amin%202021%20Page%2001.jpg)

## CS4001-2022-Fall-S1-Amin-Q1

CS4001 | Muhammad Amin | Sessional 1 | 2022 | Question 1 | Marks: not legible or not stated

Explain the effect of social stratification on professions and carrier selection.

Topic: Professionalism | Needs review: no

Identical wording across 2 records.

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Muhammad%20Amin%202022%20Page%2001.jpg)

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Sessional%201%20%28S1%29/Sessional%201%20Amin%20Fall%202022%20screenshot.jpg)

## CS4001-2024-Spring-S1-Shahzeb-Q1

CS4001 | Mr. Shahzeb Khan | Sessional 1 | 2024 | Question 1 | Marks: 5

Elaborate the issue of Professional issues in IT in Pakistan. What steps are required to tackle these issues.

Topic: Professionalism | Needs review: yes

[Original scan](../sem7/Professional%20Practices%20in%20IT/Shahzeb%20Khan/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Shahzeb%20Khan%202025%20Page%2001.jpg)

[Original scan](../sem7/Professional%20Practices%20in%20IT/Shahzeb%20Khan/Sessional%201%20%28S1%29/Facebook%20Sessional%201%20Shahzeb%20Khan%202024%20Page%2001.jpg)

## CS4001-2021-Fall-Final-Amin-Q2

CS4001 | Muhammad Amin | Final | 2021 | Question 2 | Marks: not legible or not stated

a) Discuss some procedures and elements which help in making an individual a “professional”.
b) When registering a limited company, what are the purposes of the two documents: “Article of Association” and “Memorandum of Association”. What kind of information is required in both these documents?

Topic: Professionalism and company registration | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Fall%202021%20%28Jan%202022%29%20Page%2001.jpg)

## CS4001-2025-Sessional1-Amin-Q1

CS4001 | Muhammad Amin | Sessional 1 | 2025 | Question 1 | Marks: 10

Explain how social stratification affects career opportunities and professional choices. Provide examples to support your answer.

Topic: Professionalism, society and career | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Sessional%201%20%28S1%29/Sessional%201%20Amin%20Fall%202025%20screenshot.jpg)

## CS4001-2024-Sessional2-Amin-Q3

CS4001 | Muhammad Amin | Sessional 2 | 2024 | Question 3 | Marks: 10

A startup, TechWave, sells custom software to clients across different sectors. Individual clients pay within a week, but corporate clients take up to two months, and government contracts delay payments for six months.
Problem: TechWave faces severe cash flow issues due to delayed payments from corporate and government clients. Their expenses, salaries, office rent, and equipment are depleting their reserves.
(a) How could TechWave better manage cash flow?
(b) What financial instruments (e.g., short-term loans, factoring) could help smooth their operations?
(c) How should they prioritize client engagement based on payment terms?

Topic: Project and team practice | Needs review: yes

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Sessional2/Sessional%202%20Muhammad%20Amin%20Fall%202024%20Page%2001%20screenshot.jpg)

## CS4001-2026-Fall-S1-Shahzeb-Q2

CS4001 | Mr. Shahzeb Khan | Sessional 1 | 2026 | Question 2 | Marks: 5

Sarah is managing a critical software development project for a telecommunications client. The project is already two months behind schedule, and the final deadline is approaching in four weeks. To speed things up, the client's executives instruct Sarah to add ten newly hired programmers to the team immediately.
Drawing upon the specific software engineering principles discussed in class, what "law" applies to this scenario? Explain to the executives two reasons why their proposed solution will likely make the project even later rather than speeding it up.

Topic: Project and team practice | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Shahzeb%20Khan/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Shahzeb%20Khan%202026%20Page%2001.jpg)

[Original scan](../sem7/Professional%20Practices%20in%20IT/Shahzeb%20Khan/Sessional%201%20%28S1%29/Facebook%20Sessional%201%20Shahzeb%20Khan%202026%20Page%2001.jpg)

## CS4001-2021-Fall-S1-Amin-Q2

CS4001 | Muhammad Amin | Sessional 1 | 2021 | Question 2 | Marks: not legible or not stated

Solve the case study:
Case Study: Security Threat
[Student] has chosen improvement of commercial systems and security threat as a research subject for his Informatics Ethics course. He develops an algorithm for the purpose of implementing his project in a practical process. He can the security vulnerabilities of some companies with this algorithm and he adds these vulnerabilities to his project as project grade. When one of the companies that [Student] has entered searches the source of the attack, they find university laboratory as a source of this attack and informs the chancellery of his university. Roles: 1. Company: They are in the opinion of giving punishment to the student because of creating security threat to their systems. 2. [Student]: He advocated that he has done a good project and he just found the security vulnerabilities of the company, he did not damage their system. 3. Professor: He stated that [Student] has done a great job and he did not damage network systems of the company 4. Chancellery: They are in the opinion of awakening student for executing project process in university laboratory. What in your opinion is the right decision? Justify what legal actions can be taken.

Topic: Research ethics | Needs review: yes

Identical wording across 2 records.

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Muhammad%20Amin%202021%20Page%2001.jpg)

## CS4001-2022-Fall-S1-Amin-Q2

CS4001 | Muhammad Amin | Sessional 1 | 2022 | Question 2 | Marks: not legible or not stated

Solve the case study:
Case Study: Security Threat
[Student] has chosen improvement of commercial systems and security threat as a research subject for his Informatics Ethics course. He develops an algorithm for the purpose of implementing his project in a practical process. He can the security vulnerabilities of some companies with this algorithm and he adds these vulnerabilities to his project as project grade. When one of the companies that [Student] has entered searches the source of the attack, they find university laboratory as a source of this attack and informs the chancellery of his university. Roles: 1. Company: They are in the opinion of giving punishment to the student because of creating security threat to their systems. 2. [Student]: He advocated that he has done a good project and he just found the security vulnerabilities of the company, he did not damage their system. 3. Professor: He stated that [Student] has done a great job and he did not damage network systems of the company 4. Chancellery: They are in the opinion of awakening student for executing project process in university laboratory. What in your opinion is the right decision? Justify what legal actions can be taken.

Topic: Research ethics | Needs review: yes

Identical wording across 2 records.

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Muhammad%20Amin%202022%20Page%2001.jpg)

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Sessional%201%20%28S1%29/Sessional%201%20Amin%20Fall%202022%20screenshot.jpg)

## CS4001-2024-Spring-S1-Shahzeb-Q5

CS4001 | Mr. Shahzeb Khan | Sessional 1 | 2024 | Question 5 | Marks: 20

[Student], a final-year Computer Science student specializing in cybersecurity, decides to explore the security of IoT devices as part of his research project. To demonstrate practical skills, [Student] develops a scanning tool to identify common vulnerabilities in smart home devices. During testing, the tool detects unpatched firmware issues in several commercially available devices. [Student] includes these findings in his academic report. However, one IoT company detects unusual scanning activity and traces it to [Student]’s university network. Concerned about the potential risk to users, the company files a formal complaint with the university.
Roles:
1. Company: Argues that [Student]’s scanning activity violated security protocols and posed potential harm to their customers.
2. [Student]: Claims the research was purely academic, no harm was done, and the vulnerabilities were reported responsibly in a project report.
3. Professor: Appreciates [Student]’s technical skill but acknowledges that ethical guidance on responsible disclosure was insufficient.
4. University Administration: Emphasizes that permission should be obtained and that ethical hacking guidelines should have been followed; recommends disciplinary action to educate students on legal and ethical research practices.

Questions:
a) Identify the ethical issues [Student] encountered. How could these have been mitigated?
b) Analyze the perspectives of the company, [Student], the professor, and the university administration. How do their viewpoints differ and why?
c) Explain the importance of obtaining prior authorization before testing the security of commercial devices.
d) Should the university impose disciplinary action? If yes, what form would be appropriate and educational?

Topic: Research ethics | Needs review: yes

[Original scan](../sem7/Professional%20Practices%20in%20IT/Shahzeb%20Khan/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Shahzeb%20Khan%202025%20Page%2001.jpg)

[Original scan](../sem7/Professional%20Practices%20in%20IT/Shahzeb%20Khan/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Shahzeb%20Khan%202025%20Page%2002.jpg)

[Original scan](../sem7/Professional%20Practices%20in%20IT/Shahzeb%20Khan/Sessional%201%20%28S1%29/Facebook%20Sessional%201%20Shahzeb%20Khan%202024%20Page%2001.jpg)

[Original scan](../sem7/Professional%20Practices%20in%20IT/Shahzeb%20Khan/Sessional%201%20%28S1%29/Facebook%20Sessional%201%20Shahzeb%20Khan%202024%20Page%2002.jpg)

## CS4001-2017-Spring-S1-Amin-Q2

CS4001 | Muhammad Amin | Sessional 1 | 2017 | Question 2 | Marks: not legible or not stated

a) State the Tradeoff between convenience and security with help of an example
b) Distinguish in detail between soft-loans and grants.
c) What does the [[unreadable]] “[[unreadable]]” do?

Topic: Security and finance | Needs review: yes

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Sessional%201%20%28S1%29/Sessional%201%20Amin%20Spring%202017%20Page%2002%20screenshot.jpg)

## CS4001-2021-Fall-Final-Amin-Q3

CS4001 | Muhammad Amin | Final | 2021 | Question 3 | Marks: not legible or not stated

Explain the following:
a) State the Tradeoff between convenience and security with help of an example
b) Distinguish in detail between soft-loans and grants.
d) What are Information Agents? Define and explain their types?

Topic: Security, finance and information agents | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Fall%202021%20%28Jan%202022%29%20Page%2001.jpg)

## CS4001-2021-Fall-S1-Amin-Q3

CS4001 | Muhammad Amin | Sessional 1 | 2021 | Question 3 | Marks: not legible or not stated

Explain:
1. What is Law of Credibility, or 99 % Rule? With an example?
2. Lurking on social media and original content generation with an example?

Topic: Social media | Needs review: no

Identical wording across 2 records.

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Muhammad%20Amin%202021%20Page%2001.jpg)

## CS4001-2022-Fall-S1-Amin-Q3

CS4001 | Muhammad Amin | Sessional 1 | 2022 | Question 3 | Marks: not legible or not stated

Explain:
1. What is Law of Credibility, or 99 % Rule? With an example?
2. Lurking on social media and original content generation with an example?

Topic: Social media | Needs review: no

Identical wording across 2 records.

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Muhammad%20Amin%202022%20Page%2001.jpg)

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Sessional%201%20%28S1%29/Sessional%201%20Amin%20Fall%202022%20screenshot.jpg)

## CS4001-2022-Final-MuhammadAmin-Q5

CS4001 | Muhammad Amin | Final | 2022 | Question 5 | Marks: not legible or not stated

Social stratification occurs in society; you need to elaborate on this. How these can be handled with proper professions? Attribute the properties, which makes a person professional.

Topic: Society and professionalism | Needs review: no

[Original scan](../sem7/Professional%20Practices%20in%20IT/Muhammad%20Amin/Finals/Final%20Muhammad%20Amin%20Spring%202022%20Page%2002.jpg)

## EE2003-2025-Fall-Sessional1-MaqsoodArshiAbbasi-Q4

EE2003 | Maqsood M. Khan, Arshi Parvez and M. Usman Abbasi | Sessional 1 | 2025 | Question 4 | Marks: 10

What is the value of the following after the execution of the code? [Marks: 10]
(a) AX register (before the interrupt value 0x4c00 is inserted in AX).
(b) Value at address location num3 (1-byte) and num3+1 (1-byte).
Instructions: The answer must be in Hex and neatly written in a square box.
```asm
ORG 0x0100
MOV AX, [NUM1]
MOV BL, [NUM1+1]
MOV BH, [NUM2]
ADD BX, AX
MOV CL, [NUM2+1]
MOV AX, CX
ADD AX, BX
MOV [NUM3], AX
MOV AX, 0x4C00
INT 0x21
NUM1: DB 0x64, 0xC8, 0x96
NUM2: DW 0x0BB8, 0x0FA0
NUM3: DB 0, 0, 0, 0
```

Topic: Assembly addressing and register tracing | Needs review: no

[Original scan](../sem7/Computer%20Organization%20and%20Assembly%20Language/Dr.%20Maqsood%20M.%20Khan%2C%20Ms.%20Arshi%20Parvez%20%26%20Dr.%20M.%20Usman%20Abbasi/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Dr.%20Maqsood%20M.%20Khan%2C%20Ms.%20Arshi%20Parvez%20%26%20Dr.%20M.%20Usman%20Abbasi%202025%20Page%2002.jpg)

## EE2003-2025-Fall-Sessional1-MaqsoodArshiAbbasi-Q3

EE2003 | Maqsood M. Khan, Arshi Parvez and M. Usman Abbasi | Sessional 1 | 2025 | Question 3 | Marks: 10

Consider the following code fragment for the iAPX-88 architecture: [Marks: 2+2+2+2+2]
```asm
MOV AL, 7FH
ADD AL, 01H
SUB AL, 80H
ADD AL, 7FH
```
After the execution of this sequence, determine the status (set = 1 or cleared = 0) of the following flags:
1. Zero Flag (ZF)
2. Sign Flag (SF)
3. Carry Flag (CF)
4. Auxiliary Carry Flag (AF)
5. Overflow Flag (OF)

Topic: Assembly flags | Needs review: no

[Original scan](../sem7/Computer%20Organization%20and%20Assembly%20Language/Dr.%20Maqsood%20M.%20Khan%2C%20Ms.%20Arshi%20Parvez%20%26%20Dr.%20M.%20Usman%20Abbasi/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Dr.%20Maqsood%20M.%20Khan%2C%20Ms.%20Arshi%20Parvez%20%26%20Dr.%20M.%20Usman%20Abbasi%202025%20Page%2001.jpg)

## EE2003-2025-Fall-Sessional1-MaqsoodArshiAbbasi-Q2

EE2003 | Maqsood M. Khan, Arshi Parvez and M. Usman Abbasi | Sessional 1 | 2025 | Question 2 | Marks: 10

Write an 8088-assembly program to multiply two numbers (num1 × num2) using repeated addition. Keep a loop where num1 is added num2 times. Use JNZ to check if loop counter is finished. [Marks: 10]

Topic: Assembly loops and arithmetic | Needs review: no

[Original scan](../sem7/Computer%20Organization%20and%20Assembly%20Language/Dr.%20Maqsood%20M.%20Khan%2C%20Ms.%20Arshi%20Parvez%20%26%20Dr.%20M.%20Usman%20Abbasi/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Dr.%20Maqsood%20M.%20Khan%2C%20Ms.%20Arshi%20Parvez%20%26%20Dr.%20M.%20Usman%20Abbasi%202025%20Page%2001.jpg)

## EE2003-2023-Final-Abbasi-Q4

EE2003 | Dr. Usman Abbasi | Final | 2023 | Question 4 | Marks: 15

Write a program to multiply two 32-bit numbers and store the answer in a 64-bit location. You must get your two 32-bit numbers from the stack.

Topic: Assembly programming and procedures | Needs review: no

[Original scan](../sem7/Computer%20Organization%20and%20Assembly%20Language/Dr.%20Usman%20Abbasi/Finals/Final%20Dr.%20Usman%20Abbasi%202023%20Page%2001.jpg)

## EE2003-2023-Final-Abbasi-Q5

EE2003 | Dr. Usman Abbasi | Final | 2023 | Question 5 | Marks: 10

Write a program to swap the nibbles in each byte of the AX register.

Topic: Assembly programming and procedures | Needs review: no

[Original scan](../sem7/Computer%20Organization%20and%20Assembly%20Language/Dr.%20Usman%20Abbasi/Finals/Final%20Dr.%20Usman%20Abbasi%202023%20Page%2001.jpg)

## EE2003-2023-Final-Abbasi-Q6

EE2003 | Dr. Usman Abbasi | Final | 2023 | Question 6 | Marks: 10

Write a program to find the maximum and minimum numbers from an array of ten numbers.

Topic: Assembly programming and procedures | Needs review: no

[Original scan](../sem7/Computer%20Organization%20and%20Assembly%20Language/Dr.%20Usman%20Abbasi/Finals/Final%20Dr.%20Usman%20Abbasi%202023%20Page%2001.jpg)

## EE2003-2023-Final-Abbasi-Q2

EE2003 | Dr. Usman Abbasi | Final | 2023 | Question 2 | Marks: 10

Develop a code to clear the screen that has a dimension of 80*50. The Starting physical address of the video memory is 0xb8000.

Topic: Input, output and interrupts | Needs review: no

[Original scan](../sem7/Computer%20Organization%20and%20Assembly%20Language/Dr.%20Usman%20Abbasi/Finals/Final%20Dr.%20Usman%20Abbasi%202023%20Page%2001.jpg)

## EE2003-2023-Final-Abbasi-Q3

EE2003 | Dr. Usman Abbasi | Final | 2023 | Question 3 | Marks: 20

Create a code to print your roll number right in the middle of the screen that has a dimension of 80*25. The starting physical address of the video memory is 0xb8000. For example, as given in the picture. For blinking in white with a grey background, you may use 0x07FF as an attribute.
[The sample output image is omitted; it shows a roll number.]

Topic: Input, output and interrupts | Needs review: yes

[Original scan](../sem7/Computer%20Organization%20and%20Assembly%20Language/Dr.%20Usman%20Abbasi/Finals/Final%20Dr.%20Usman%20Abbasi%202023%20Page%2001.jpg)

## EE2003-2025-Fall-Sessional1-MaqsoodArshiAbbasi-Q1

EE2003 | Maqsood M. Khan, Arshi Parvez and M. Usman Abbasi | Sessional 1 | 2025 | Question 1 | Marks: 10

(a) Compute the address lines, if the memory size is 512 Megabytes and each slot is byte addressable.
(b) What will be the starting and the ending address (in Hex)?
(c) What if the number of addresses are increased by 10, how many further address lines need to be added?
[Marks: 5+2+3]

Topic: Memory addressing | Needs review: no

[Original scan](../sem7/Computer%20Organization%20and%20Assembly%20Language/Dr.%20Maqsood%20M.%20Khan%2C%20Ms.%20Arshi%20Parvez%20%26%20Dr.%20M.%20Usman%20Abbasi/Sessional%201%20%28S1%29/Sessional%201%20%28S1%29%20Dr.%20Maqsood%20M.%20Khan%2C%20Ms.%20Arshi%20Parvez%20%26%20Dr.%20M.%20Usman%20Abbasi%202025%20Page%2001.jpg)

## EE2003-2023-Final-Abbasi-Q1

EE2003 | Dr. Usman Abbasi | Final | 2023 | Question 1 | Marks: 5

Consider the following three segment-offset pairs. From the table, tick mark the box to which the physical addresses of these pairs point. Just place arrows.
Segment-Offset Pair: 1DDD:0100; 1DED:0000; 1DCD:0200.
Physical Memory: 1DED0; 1EED2; 1FED4.

Topic: Memory and data representation | Needs review: no

[Original scan](../sem7/Computer%20Organization%20and%20Assembly%20Language/Dr.%20Usman%20Abbasi/Finals/Final%20Dr.%20Usman%20Abbasi%202023%20Page%2001.jpg)

## EL2003-2015-Final-Zohra-Task3

EL2003 | Ahsina Zohra | Final Lab Exam | 2015 | Question Task 3 | Marks: not legible or not stated

Write a program that (write procedure for each step):
• Create a Struct of employee with attributes: {name, education, experience, salary history (contains last four salary information), expected salary}
• Create an array of three employees
• Initialize the values
• Based on salary history, education and experience calculate the expected salary of each employee and store in expected salary attribute.
Note: expected salary = (sal1/10+sal2/10+sal3/10+sal4/10)*(experience/4)+sal4
• Display all employees’ data along with calculated expected salary in proper format.

Topic: Assembly programming | Needs review: yes

[Original scan](../sem7/Computer%20Organization%20and%20Assembly%20Language%20-%20Lab/Ahsina%20Zohra/Finals/Final%20Ahsina%20Zohra%202015%20Page%2001.jpg)

## EL2003-2018-LabExam-Yousaf-Q1

EL2003 | Muhammad Yousaf | Lab Exam | 2018 | Question 1 | Marks: 10

Declare a 2D array of 4x4, write initialize and print procedures. Must input values from user in initialize procedure, find 2nd minimum and 3rd maximum in a separate procedure? [4 marks]
Write isSymmetric procedure to check above square matrix is symmetric or not? [4 marks]
Note: A matrix is symmetric if corresponding entries of main diagonal are same.

Topic: Assembly programming | Needs review: yes

[Original scan](../sem7/Computer%20Organization%20and%20Assembly%20Language%20-%20Lab/Muhammad%20Yousaf/Finals/Final%20Muhammad%20Yousaf%202018%20Page%2001.jpg)

## EL2003-2018-LabExam-Yousaf-Q3

EL2003 | Muhammad Yousaf | Lab Exam | 2018 | Question 3 | Marks: 10

Write a program to input any positive integer from user and tell whether the entered integer is nearly even, nearly odd or zombie. A number is nearly even if even_digits are greater than odd_digits in it. A number is nearly odd if odd_digits are greater than even_digits in it. A number is zombie if even_digits and odd_digits are equal in it.
[The original includes sample execution outputs, omitted as answers.]

Topic: Assembly programming | Needs review: no

[Original scan](../sem7/Computer%20Organization%20and%20Assembly%20Language%20-%20Lab/Muhammad%20Yousaf/Finals/Final%20Muhammad%20Yousaf%202018%20Page%2001.jpg)

## EL2003-2018-LabExam-Yousaf-Q4

EL2003 | Muhammad Yousaf | Lab Exam | 2018 | Question 4 | Marks: 10

Write an assembly language program to input any string of 30 characters or more from user and do the followings:
(a) Count the occurrences of each vowel separately and show them on console? [5 marks]
(b) Only convert the vowels into uppercase and show the updated string on? [5 marks]

Topic: Assembly programming | Needs review: yes

[Original scan](../sem7/Computer%20Organization%20and%20Assembly%20Language%20-%20Lab/Muhammad%20Yousaf/Finals/Final%20Muhammad%20Yousaf%202018%20Page%2001.jpg)

## EL2003-2018-LabExam-Yousaf-Q5

EL2003 | Muhammad Yousaf | Lab Exam | 2018 | Question 5 | Marks: 10

Write an assembly language program to input an integer number and check whether it is Automorphic or not. An automorphic number is a number whose square “ends” in the same digits as the number itself i.e. 5² = 25, 6² = 36, 76² = 5776, 25² = 625 so 5, 6, 76, 25 are all automorphic numbers.

Topic: Assembly programming | Needs review: no

[Original scan](../sem7/Computer%20Organization%20and%20Assembly%20Language%20-%20Lab/Muhammad%20Yousaf/Finals/Final%20Muhammad%20Yousaf%202018%20Page%2001.jpg)

## EL2003-2026-MidTerm-Saad-Q1

EL2003 | Saad Ahmad | Mid Term | 2026 | Question 1 | Marks: 8

The Data Wallet [8 marks, 50 mins]

[Student] has 500 MB of mobile data left. He buys two bundles of 200 MB and 150 MB, then uses 320 MB watching lectures. Write a program that works out how much data he has left, and keeps a backup copy of the bundles.

Part A: Data Setup [1 mark]
Declare these word variables:
balance: dw 500
bundles: dw 200, 150
used: dw 320
final: dw 0
backup: dw 0, 0

Part B: [[unreadable]]
• [[unreadable]]
• Access both bundles through the single label bundles plus an offset (e.g. [bundles + 2]).

Part C: Backup [2 marks]
• Copy both bundle values into the backup array. The bundles array must stay unchanged.

Part D: Short Answers (as comments) [2 marks]
(i) Why is the second bundle at bundles + 2 and not bundles + 1?
(ii) Why can’t you copy with mov [backup], [bundles]?

[Printed expected results and handwritten workings omitted as answers.]

Topic: Assembly programming | Needs review: yes

[Original scan](../sem7/Computer%20Organization%20and%20Assembly%20Language%20-%20Lab/Saad%20Ahmad/Sessional%201%20%28S1%29/Facebook%20Midterm%20Saad%20Ahmad%202026%20Page%2001.jpg)

## EL2003-2026-MidTerm-Saad-Q2

EL2003 | Saad Ahmad | Mid Term | 2026 | Question 2 | Marks: 12

The Naan Price Board [12 marks, 70 mins]

[[unreadable]] runs a tandoor in Qissa Khwani Bazaar. One naan costs 15 rupees. He wants a price board showing the price of 1 to 8 naans, and every Friday he gives 5 rupees off each price on the board.

Both parts must use a loop with a counter in CX, sub cx, 1 and jnz (as in ADD.ASM), and access the array only through BX as a pointer ([bx]).

Part A: Data Setup [2 marks]
Declare the following (prices is a word array of 8 items):
rate: dw 15
off: dw 5
prices: dw [[unreadable]]

Part B: Build the Price Board [5 marks]
• Fill prices so that slot 1 holds the price of 1 naan, slot 2 the price of 2 naans, and so on up to 8.
• Do not use mul. Hint: each price is the previous price plus rate.
• Read the rate from memory ([rate]), not as the constant 15.

Part C: Friday Discount [3 marks]
• In a second loop, subtract off from every price and store it back in the same array.

Part D: Short Answers (as comments) [2 marks]
(i) Which flag does jnz check, and how does sub cx, 1 make the loop stop?
(ii) Why do you add 2 to BX and not 1 after each element?

[Printed expected results and handwritten workings omitted as answers.]

Topic: Assembly programming | Needs review: yes

[Original scan](../sem7/Computer%20Organization%20and%20Assembly%20Language%20-%20Lab/Saad%20Ahmad/Sessional%201%20%28S1%29/Facebook%20Midterm%20Saad%20Ahmad%202026%20Page%2002.jpg)

## EL2003-2015-Final-Zohra-Task2

EL2003 | Ahsina Zohra | Final Lab Exam | 2015 | Question Task 2 | Marks: not legible or not stated

Write a program that:
• Take string as an input from the user (write procedure)
• Find the frequency of each character in string (write recursive procedure)
• Store its frequency in array (write procedure)
• At the end, display the character and its frequency (write procedure).

Topic: Procedures, stack and calling conventions | Needs review: no

[Original scan](../sem7/Computer%20Organization%20and%20Assembly%20Language%20-%20Lab/Ahsina%20Zohra/Finals/Final%20Ahsina%20Zohra%202015%20Page%2001.jpg)

## EL2003-2018-LabExam-Yousaf-Q2

EL2003 | Muhammad Yousaf | Lab Exam | 2018 | Question 2 | Marks: 10

Write an assembly language program to calculate sum of the following series up to n-terms where variable “n” and “x” will be input by user:
Sum = 1 - x³/3! + x⁵/5! - x⁷/7! + x⁹/9! ...
Note: Write separate procedures for finding power and factorial of a number.

Topic: Procedures, stack and calling conventions | Needs review: no

[Original scan](../sem7/Computer%20Organization%20and%20Assembly%20Language%20-%20Lab/Muhammad%20Yousaf/Finals/Final%20Muhammad%20Yousaf%202018%20Page%2001.jpg)
