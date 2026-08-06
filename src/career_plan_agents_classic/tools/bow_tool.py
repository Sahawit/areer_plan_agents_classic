from crewai.tools import tool
from sklearn.feature_extraction.text import CountVectorizer

@tool("Bag of Words Extractor")
def extract_bag_of_words(text: str) -> str:
    """
    เครื่องมือสำหรับวิเคราะห์ข้อความด้วยเทคนิค Bag-of-Words (BoW)
    จะทำการนับความถี่ของคำในข้อความ และส่งคืนผลลัพธ์เป็นคำศัพท์พร้อมจำนวนครั้งที่ปรากฏ
    """
    if not text or len(text.strip()) == 0:
        return "ไม่มีข้อความสำหรับวิเคราะห์"

    try:
        # สร้าง CountVectorizer เพื่อแปลงข้อเป็น Bag-of-Words
        vectorizer = CountVectorizer(token_pattern=r'(?u)\b\w+\b')
        X = vectorizer.fit_transform([text])
        
        # ดึงรายชื่อคำ (Vocabulary) และความถี่ (Word Counts)
        words = vectorizer.get_feature_names_out()
        counts = X.toarray()[0]
        
        # จับคู่คำและความถี่ แล้วเรียงลำดับจากคำที่พบมากที่สุดไปน้อยที่สุด
        word_freq = list(zip(words, counts))
        word_freq.sort(key=lambda x: x[1], reverse=True)
        
        # แปลงผลลัพธ์เป็นข้อความให้อ่านง่าย
        result_lines = ["=== ผลการวิเคราะห์ Bag-of-Words (ความถี่ของคำ) ==="]
        for word, count in word_freq[:15]:  # ดึง 15 คำแรกที่พบบ่อยสุด
            result_lines.append(f"- '{word}': พบ {count} ครั้ง")
            
        return "\n".join(result_lines)
    except Exception as e:
        return f"เกิดข้อผิดพลาดในการประมวลผล Bag-of-Words: {str(e)}"