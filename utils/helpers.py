import re

def limpiar_texto(texto: str) -> str:
    texto_limpio = re.sub(r'[^\w\s\u00C0-\u017F:().?,\u00BF\u00A1/-]', '', texto)
    texto_limpio = re.sub(r'\n+', ' ', texto_limpio)
    texto_limpio = re.sub(r'[ ]{2,}', ' ', texto_limpio)
    return texto_limpio.strip()