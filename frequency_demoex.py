from convertion.frequency import count_word_frequency

text = """
Hello hello world! 
안녕 세상아, 안녕 파이썬! Python python PYTHON!!
"""

result = count_word_frequency(text)

print("단어 빈도 결과:")
for word, freq in result.items():
    print(f"{word}: {freq}")