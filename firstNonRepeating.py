word = 'aaab'

def non_repeating_char(word):
    chars = []
    seen = []
    
    for letter in word:
        chars.append(letter)
    
    for char in chars:
        if char in seen:
            seen.remove(char)
        else:
            seen.append(char)
    
    if len(seen) == 0:
        return None
    else:       
        return seen[0]
    
print(f"Non repeating letter: '{non_repeating_char(word)}'")