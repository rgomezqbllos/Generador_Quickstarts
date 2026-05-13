import sys
import os

try:
    from pypdf import PdfReader
except ImportError:
    print("Error: La librería 'pypdf' no está instalada. Ejecute: pip install pypdf")
    sys.exit(1)

def scrape_pdf(file_path, keywords, context_lines=20):
    if not os.path.exists(file_path):
        return f"Error: Archivo no encontrado en {file_path}"

    reader = PdfReader(file_path)
    extracted_text = []
    
    # Convertir keywords a minúsculas para búsqueda insensible
    keywords = [k.lower() for k in keywords]

    for i, page in enumerate(reader.pages):
        text = page.extract_text()
        if any(key in text.lower() for key in keywords):
            extracted_text.append(f"--- PÁGINA {i+1} ---")
            extracted_text.append(text)
    
    if not extracted_text:
        return "No se encontró información relevante para las palabras clave proporcionadas."
    
    return "\n".join(extracted_text)

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Uso: python pdf_scraper.py <ruta_pdf> <keyword1> <keyword2> ...")
        sys.exit(1)
    
    pdf_path = sys.argv[1]
    search_keywords = sys.argv[2:]
    
    print(scrape_pdf(pdf_path, search_keywords))
