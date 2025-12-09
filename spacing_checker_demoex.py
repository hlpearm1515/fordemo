from convertion.spacing_checker import _apply_common_errors, _apply_regex_rules, correct_spacing

text = "그일은최선을다할만큼가치가있다고할만하다 다시검토해봐야한다 끝내고싶다 알수있다"

print("\n=== 1) 원본 ===")
print(text)

# 1. COMMON_ERRORS 사전 기반 교정 적용
step1 = _apply_common_errors(text)
print("\n=== 2) COMMON_ERRORS 적용 결과 ===")
print(step1)

# 2. 정규식 규칙 적용
step2 = _apply_regex_rules(step1)
print("\n=== 3) 정규식 규칙 적용 결과 ===")
print(step2)

# 3. 최종 correct_spacing 적용

final = correct_spacing(text)
print("\n=== 4) correct_spacing 최종 결과 ===")
print(final)

