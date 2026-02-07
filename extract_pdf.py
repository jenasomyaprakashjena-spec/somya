import pypdf
import sys
import re

def clean_text(text):
    # Remove spaces between characters if it looks like spaced out text
    # e.g. "H e l l o" -> "Hello"
    # This is a simple heuristic: if we see single char followed by space repeatedly
    # But it might be safer to just dump it and let the LLM read it.
    # However, for "P R O F I L E", it's distinct.
    # Let's just save the raw text first.
    return text

def extract_text_from_pdf(pdf_path, output_path):
    try:
        reader = pypdf.PdfReader(pdf_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(text)
        return "Text saved to " + output_path
    except Exception as e:
        return str(e)

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python extract_pdf.py <pdf_path> <output_path>")
        sys.exit(1)
    
    pdf_path = sys.argv[1]
    output_path = sys.argv[2]
    result = extract_text_from_pdf(pdf_path, output_path)
    print(result)
