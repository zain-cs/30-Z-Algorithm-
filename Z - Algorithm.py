def calculate_z_array(s):
    n = len(s)
    Z = [0] * n
    left, right = 0, 0

    for i in range(1, n):
        if i <= right:
            Z[i] = min(right - i + 1, Z[i - left])

        while i + Z[i] < n and s[Z[i]] == s[i + Z[i]]:
            Z[i] += 1

        if i + Z[i] - 1 > right:
            left, right = i, i + Z[i] - 1

    return Z


def z_algorithm(text, pattern):
    concat = pattern + "$" + text  # Special character to separate
    Z = calculate_z_array(concat)
    result = []

    for i in range(len(pattern) + 1, len(concat)):
        if Z[i] == len(pattern):
            result.append(i - len(pattern) - 1)  # Match found

    return result


# Example Usage
text = "ababcababcab"
pattern = "ababc"
print("Pattern found at indices:", z_algorithm(text, pattern))

