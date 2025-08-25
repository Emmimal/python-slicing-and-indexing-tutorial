class TextProcessor:
    """A comprehensive text processing tool using slicing and indexing"""
    
    def __init__(self, text):
        self.original_text = text
        self.words = text.split() if text else []
        self.sentences = self._split_sentences(text)
    
    def _split_sentences(self, text):
        """Split text into sentences"""
        if not text:
            return []
        
        sentences = []
        current_sentence = ""
        
        for i, char in enumerate(text):
            current_sentence += char
            
            # Check for sentence endings
            if char in '.!?':
                # Look ahead to see if this is really the end
                if i + 1 >= len(text) or text[i + 1] == ' ':
                    sentences.append(current_sentence.strip())
                    current_sentence = ""
        
        # Add any remaining text
        if current_sentence.strip():
            sentences.append(current_sentence.strip())
        
        return sentences
    
    def get_summary(self):
        """Get a summary of the text"""
        return {
            'characters': len(self.original_text),
            'words': len(self.words),
            'sentences': len(self.sentences),
            'first_word': self.words[0] if self.words else '',
            'last_word': self.words[-1] if self.words else '',
            'longest_word': max(self.words, key=len) if self.words else '',
            'shortest_word': min(self.words, key=len) if self.words else ''
        }
    
    def extract_word_at_position(self, position):
        """Extract word at specific position with context"""
        if 0 <= position < len(self.words):
            # Get context (2 words before and after)
            start = max(0, position - 2)
            end = min(len(self.words), position + 3)
            
            context = self.words[start:end]
            target_word = self.words[position]
            
            return {
                'word': target_word,
                'position': position,
                'context': context,
                'context_positions': list(range(start, end))
            }
        return None
    
    def find_word_positions(self, target_word):
        """Find all positions of a specific word"""
        positions = []
        for i, word in enumerate(self.words):
            # Remove punctuation for comparison
            clean_word = ''.join(c for c in word if c.isalpha())
            if clean_word.lower() == target_word.lower():
                positions.append(i)
        return positions
    
    def get_text_slice(self, start_word, end_word):
        """Get a slice of text from start_word to end_word"""
        if start_word < 0 or end_word >= len(self.words) or start_word > end_word:
            return ""
        
        word_slice = self.words[start_word:end_word + 1]
        return ' '.join(word_slice)
    
    def analyze_sentence(self, sentence_number):
        """Analyze a specific sentence"""
        if 0 <= sentence_number < len(self.sentences):
            sentence = self.sentences[sentence_number]
            sentence_words = sentence.split()
            
            return {
                'sentence': sentence,
                'word_count': len(sentence_words),
                'character_count': len(sentence),
                'first_word': sentence_words[0] if sentence_words else '',
                'last_word': sentence_words[-1] if sentence_words else '',
                'has_punctuation': sentence[-1] in '.!?' if sentence else False
            }
        return None
    
    def get_initials(self):
        """Get initials from the first letter of each word"""
        initials = ""
        for word in self.words:
            if word and word[0].isalpha():
                initials += word[0].upper()
        return initials
    
    def reverse_words(self):
        """Return text with word order reversed"""
        return ' '.join(self.words[::-1])
    
    def get_middle_text(self, percentage=0.5):
        """Get the middle portion of text"""
        if not self.words:
            return ""
        
        total_words = len(self.words)
        middle_size = int(total_words * percentage)
        start = (total_words - middle_size) // 2
        end = start + middle_size
        
        return ' '.join(self.words[start:end])

# Test the TextProcessor
sample_text = """Python is a powerful programming language. It is easy to learn and fun to use. 
Many companies use Python for data science, web development, and automation. 
The syntax is clean and readable, making it perfect for beginners."""

processor = TextProcessor(sample_text)

print("=== TEXT ANALYSIS RESULTS ===")
print()

# Basic summary
summary = processor.get_summary()
print("SUMMARY:")
for key, value in summary.items():
    print(f"  {key}: {value}")
print()

# Analyze specific words
print("WORD ANALYSIS:")
word_5 = processor.extract_word_at_position(5)
if word_5:
    print(f"Word at position 5: '{word_5['word']}'")
    print(f"Context: {word_5['context']}")
print()

# Find specific words
python_positions = processor.find_word_positions("Python")
print(f"'Python' appears at positions: {python_positions}")
print()

# Analyze sentences
print("SENTENCE ANALYSIS:")
for i in range(len(processor.sentences)):
    analysis = processor.analyze_sentence(i)
    if analysis:
        print(f"Sentence {i + 1}: {analysis['word_count']} words, {analysis['character_count']} chars")
        print(f"  Content: {analysis['sentence']}")
print()

# Get text portions
print("TEXT PORTIONS:")
print(f"First 10 words: {processor.get_text_slice(0, 9)}")
print(f"Middle 50%: {processor.get_middle_text(0.5)}")
print(f"Initials: {processor.get_initials()}")
print()

print(f"Reversed word order: {processor.reverse_words()}")
