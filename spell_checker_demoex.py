# (Levenshtein) 모듈 설치 필요
from convertion.spell_checker import SimpleSpellChecker


# 사전에 넣을 단어 리스트
dictionary = [
    "파이썬",
    "공부",
    "재밌다",
    "하고",
    "싶다",
    "오늘",
    "날씨",
    "좋다"
]

# 철자 검사기 생성
checker = SimpleSpellChecker(dictionary)

# 예시 문장 (일부 오타 포함)
sentence = "파이선 공보 재밋다 하구 싶다 옽늘 날씨 조타"

print("원본 문장:")
print(sentence)

# 철자 교정
corrected = checker.check_sentence(sentence)

print("\n교정된 문장:")
print(corrected)
