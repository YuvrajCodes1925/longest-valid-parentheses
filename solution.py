def longest_valid_parentheses(s):
    stack = [-1]
    longest = 0

    for i, ch in enumerate(s):
        if ch == "(":
            stack.append(i)
        else:
            stack.pop()

            if not stack:
                stack.append(i)
            else:
                current_length = i - stack[-1]
                if current_length > longest:
                    longest = current_length

    return longest



print("Enter a string containing only '(' and ')' characters.")
s = input("Input: ")

result = longest_valid_parentheses(s)

print("Output:", result)