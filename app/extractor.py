from typing import Protocol

from google import genai

from app.schemas import BonErgebnis
import base64


MODEL = "gemini-3.6-flash"

PROMPT = """Lies diesen Kassenbon.
- preis ist der Gesamtpreis der Zeile, nicht der Einzelpreis.
- Pfand ist ein eigener Artikel.
- Wenn haendler, datum, uhrzeit oder summe nicht lesbar sind: null. Nichts raten."""


class GeminiExtractor(): 
    def __init__(self):
        self.client = genai.Client(http_options={"timeout": 120_000})

    def extract_bon(self, image_bytes: bytes, mime_type: str) -> BonErgebnis:

        bild_text = base64.b64encode(image_bytes).decode("utf-8")
        antwort = self.client.interactions.create(
            model=MODEL,
            input=[
                {"type": "text", "text": PROMPT},
                {"type": "image", "data": bild_text, "mime_type": mime_type},
            ],
            response_format={
                "type": "text",
                "mime_type": "application/json",
                "schema": BonErgebnis.model_json_schema(),
            },
            store=False
        )
        return BonErgebnis.model_validate_json(antwort.output_text)
