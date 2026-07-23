# Longest Valid Parentheses

This repository contains the solution to the **Longest Valid Parentheses** programming problem implemented in **Python**.

## Problem Statement

Given a string containing only the characters `'('` and `')'`, determine the length of the **longest valid (well-formed) parentheses substring**.

### Example 1

**Input**
```
(()
```

**Output**
```
2
```

**Explanation**

The longest valid parentheses substring is `()`.

---

### Example 2

**Input**
```
)()())
```

**Output**
```
4
```

**Explanation**

The longest valid parentheses substring is `()()`.

---

### Example 3

**Input**
```

```

**Output**
```
0
```

---

## Solution Approach

The solution uses a **stack** to keep track of indices of unmatched opening parentheses.

- Initialize the stack with `-1` as a base index.
- Push the index of every `'('` encountered.
- For every `')'`, pop from the stack.
- If the stack becomes empty, push the current index as the new base.
- Otherwise, calculate the current valid substring length using the current index and the top of the stack.
- Keep track of the maximum valid length found.

---

## Time Complexity

```
O(n)
```

where **n** is the length of the input string.

## Space Complexity

```
O(n)
```

---

## Project Structure

```
longest-valid-parentheses/
│
├── solution.py
└── README.md
```

---

## How to Run

Clone the repository:

```bash
git clone https://github.com/YuvrajCodes1925/longest-valid-parentheses.git
```

Move into the project directory:

```bash
cd longest-valid-parentheses
```

Run the program:

```bash
python solution.py
```

Enter the input string when prompted.

Example:

```
Enter a string containing only '(' and ')' characters.
Input: )()())
Output: 4
```

---

## Author

**Yuvraj Singh**

B.Tech, Computer Science & Engineering (AI & ML)  
Vellore Institute of Technology, Chennai

📧 Email: ysbhati1925@gmail.com

📱 Phone: +91-8905941925

🔗 GitHub: https://github.com/YuvrajCodes1925

🔗 LinkedIn: https://www.linkedin.com/in/yuvrajsingh1925/