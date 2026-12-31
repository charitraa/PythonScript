"""
Text Case Converter Module and Script

This module provides a practical, beginner-friendly utility class to convert
text between various common casing formats (Upper, Lower, Title, Snake, Kebab, 
Camel, and Pascal case). It uses only the Python standard library.
"""

import re


class TextConverter:
    """A utility class for converting text strings into different case styles."""

    @staticmethod
    def to_uppercase(text: str) -> str:
        """Convert all characters to uppercase."""
        return text.upper()

    @staticmethod
    def to_lowercase(text: str) -> str:
        """Convert all characters to lowercase."""
        return text.lower()

    @staticmethod
    def to_title_case(text: str) -> str:
        """Capitalize the first letter of each word."""
        return text.title()

    @staticmethod
    def _extract_words(text: str) -> list:
        """Helper method to break a string into words based on spaces, underscores,

        hyphens, or camelCase transitions.
        """
        # Insert a space before capital letters if it looks like camelCase
        s1 = re.sub(r'(.)([A-Z][a-z]+)', r'\1 \2', text)
        s2 = re.sub(r'([a-z0-9])([A-Z])', r'\1 \2', s1)
        
        # Replace non-alphanumeric characters (like hyphens, underscores) with spaces
        normalized = re.sub(r'[^a-zA-Z0-9]+', ' ', s2)
        
        # Split into a list of words, filtering out empty strings
        return normalized.split()

    @classmethod
    def to_snake_case(cls, text: str) -> str:
        """Convert text to snake_case (lowercase words separated by underscores)."""
        words = cls._extract_words(text)
        return "_".join(word.lower() for word in words)

    @classmethod
    def to_kebab_case(cls, text: str) -> str:
        """Convert text to kebab-case (lowercase words separated by hyphens)."""
        words = cls._extract_words(text)
        return "-".join(word.lower() for word in words)

    @classmethod
    def to_camel_case(cls, text: str) -> str:
        """Convert text to camelCase (first word lowercase, subsequent words capitalized)."""
        words = cls._extract_words(text)
        if not words:
            return ""
        
        first_word = words[0].lower()
        subsequent_words = [word.capitalize() for word in words[1:]]
        return first_word + "".join(subsequent_words)

    @classmethod
    def to_pascal_case(cls, text: str) -> str:
        """Convert text to PascalCase (all words capitalized, no separators)."""
        words = cls._extract_words(text)
        return "".join(word.capitalize() for word in words)


if __name__ == "__main__":
    # Example usage demonstrating the TextConverter features
    sample_text = "hello world from Python-script"
    
    print(f"Original Text:  {sample_text}\n")
    print(f"Uppercase:      {TextConverter.to_uppercase(sample_text)}")
    print(f"Lowercase:      {TextConverter.to_lowercase(sample_text)}")
    print(f"Title Case:     {TextConverter.to_title_case(sample_text)}")
    print(f"Snake Case:     {TextConverter.to_snake_case(sample_text)}")
    print(f"Kebab Case:     {TextConverter.to_kebab_case(sample_text)}")
    print(f"Camel Case:     {TextConverter.to_camel_case(sample_text)}")
    print(f"Pascal Case:    {TextConverter.to_pascal_case(sample_text)}")
