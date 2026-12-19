class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        i = 0  # Pointer to current position in s
        
        for word in words:
            # Check if remaining characters in s start with current word
            if i + len(word) > len(s):
                return False
            
            # Compare word with substring of s starting at position i
            if s[i:i + len(word)] != word:
                return False
            
            # Advance pointer
            i += len(word)
            
            # If we've matched the entire string, return true
            if i == len(s):
                return True
        
        # If we've processed all words but haven't matched entire s
        return False