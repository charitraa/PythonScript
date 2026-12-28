"""
Morse Code Translator

A beginner-friendly Python script to translate plain text into Morse code
and vice versa. Uses only Python's built-in standard library.
"""

# Dictionary mapping standard English letters and numbers to Morse code
MORSE_CODE_DICT = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.',
    'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
    'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
    'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
    'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
    'Z': '--..', '1': '.----', '2': '..---', '3': '...--', '4': '....-',
    '5': '.....', '6': '-....', '7': '--...', '8': '---..', '9': '----.',
    '0': '-----', ',': '--..--', '.': '.-.-.-', '?': '..--..', '/': '-..-.',
    '-': '-....-', '(': '-.--.', ')': '-.--.-'
}

# Create a reverse dictionary for decoding (Morse code -> English)
# We use dict comprehension to swap keys and values
REVERSE_MORSE_DICT = {value: key for key, value in MORSE_CODE_DICT.items()}


def text_to_morse(text):
    """
    Converts a string of plain text into Morse code.
    Letters are separated by a space, and words are separated by a forward slash (/).
    """
    text = text.upper()
    morse_translation = []
    
    for char in text:
        if char in MORSE_CODE_DICT:
            # Append the Morse code for the character
            morse_translation.append(MORSE_CODE_DICT[char])
        elif char == ' ':
            # Use a slash to represent spaces between words
            morse_translation.append('/')
        else:
            # Ignore characters that are not in our dictionary
            continue
            
    # Join the list of Morse symbols with spaces
    return ' '.join(morse_translation)


def morse_to_text(morse_code):
    """
    Converts a string of Morse code back into plain text.
    Letters must be separated by spaces, and words must be separated by slashes (/).
    """
    # Standardize spaces around the slash to make splitting easier
    morse_code = morse_code.replace(' / ', ' /').replace('/', ' / ')
    
    # Split the input into individual words/symbols
    words = morse_code.split(' / ')
    plain_text_words = []
    
    for word in words:
        # Split each word into individual letter codes
        letters = word.split()
        decoded_letters = []
        
        for letter in letters:
            if letter in REVERSE_MORSE_DICT:
                decoded_letters.append(REVERSE_MORSE_DICT[letter])
            else:
                # If the code is unknown, keep a placeholder
                decoded_letters.append('?')
                
        # Join the letters to form a word and add to our sentence list
        plain_text_words.append(''.join(decoded_letters))
        
    # Join the words together with spaces
    return ' '.join(plain_text_words)


if __name__ == "__main__":
    # Example usage of the translator
    
    print("--- Morse Code Translator Demo ---\n")
    
    # 1. Text to Morse Code
    original_text = "SOS Python"
    morse_result = text_to_morse(original_text)
    
    print(f"Original Text: {original_text}")
    print(f"Morse Code:    {morse_result}\n")
    
    # 2. Morse Code to Text
    original_morse = "... --- ... / .--. -.-- - .... --- -."
    text_result = morse_to_text(original_morse)
    
    print(f"Original Morse: {original_morse}")
    print(f"Decoded Text:   {text_result}")
