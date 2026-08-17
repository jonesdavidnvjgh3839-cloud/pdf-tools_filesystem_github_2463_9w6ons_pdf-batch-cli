import json

def extract(pdf_path: str) -> dict:
    return {"text": "extracted text"}

if __name__ == "__main__":
    print(json.dumps(extract("input.pdf")))
