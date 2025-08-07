def preprocess_text(text):
    # Function to preprocess text (e.g., remove special characters, lowercasing)
    cleaned_text = ''.join(e for e in text if e.isalnum() or e.isspace()).lower()
    return cleaned_text

def format_answer(answer):
    # Function to format the generated answer for better readability
    return answer.strip().capitalize() + '.' if not answer.endswith('.') else answer.strip()

def split_text_into_chunks(text, chunk_size=512):
    # Function to split text into smaller chunks for processing
    return [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]