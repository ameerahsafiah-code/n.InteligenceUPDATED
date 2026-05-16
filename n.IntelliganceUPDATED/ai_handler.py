import os
from groq import Groq
import json
from dotenv import load_dotenv
load_dotenv()

class AIHandler:
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        if self.api_key:
            self.client = Groq(api_key=self.api_key)
        else:
            self.client = None
    # Di dalam ai_handler.py

    def analyze_market(self, topic, lang="Bahasa Melayu Korporat"):
        if not self.client:
            return {"error": "API Key tidak dijumpai."}

        # Gunakan pembolehubah 'lang' di dalam prompt
        prompt = f"""
        Analisis mendalam topik: '{topic}'.
        Sila berikan output dalam format JSON SAHAJA dengan struktur:
        {{
            "sentimen_skor": (0-100),
            "trend_status": "Sila nyatakan status trend dalam {lang}",
            "anggaran_harga_pasaran": "Harga dalam RM atau USD",
            "saiz_pasaran": "Ulasan saiz pasaran",
            "swot": {{
                "kekuatan": ["poin 1", "poin 2"],
                "kelemahan": ["poin 1", "poin 2"],
                "peluang": ["poin 1", "poin 2"],
                "ancaman": ["poin 1", "poin 2"]
            }},
            "nasihat_pelaburan": "Ulasan risiko"
        }}
        PENTING: Semua teks ulasan mestilah dalam {lang}.
        """
        try:
            response = self.client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model="llama-3.3-70b-versatile",
                response_format={"type": "json_object"}
            )
            return json.loads(response.choices[0].message.content)
        except Exception as e:
            return {"error": f"Ralat AI: {str(e)}"}