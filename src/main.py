# 주석
"""
긴 문장 주석
AI 시대 파이썬은 국민교양언어
-특징으로는 간결하다
-키워드가 35개밖에 안됨
 AI웹 / 앱 서비스를 빠르게 개발할 수 있다
 특히 AI 모델의 90% 는 파이썬 환경에서  학습하였다 -> AI 라이브러리가 많다
 """

# 1. 변수 : 자료형(문자, 숫자, bool) 을 적지 않는다
gold = 100
name = "카피바라"
isFever = False
print(name)
print(isFever)

# 2. 함수 : def 로 선언하고, 매개변수와 반환타입은 힌트로 표현한다
# 3. 세미콜론, 중괄호를 쓰지 않고 들여쓰기로 구분한다
def add(num1, num2):
    return num1 + num2

print(add(3,2))

# 4. 조건문
if gold >= 100 and isFever:
    print("피버모드 활성화")
else:
    print("돈이 부족합니다")