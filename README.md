# 심준범 202630114
## 11월 26일: 재귀 함수와 반복문

재귀 함수는 함수 안에서 자기 자신을 다시 호출하는 함수입니다. 재귀를 사용할 때는 반복을 멈추는 조건인 **기저 조건**이 필요합니다.

## 재귀 함수의 기본 구조

함수가 자기 자신을 호출하고, 호출이 끝나면 이전 단계로 돌아오는 모습을 확인할 수 있습니다.

```python
def callback(count):
    count -= 1

    if count == 0:
        print("카운트가 0이 되어 실행을 멈춥니다.")
        return

    print("함수 실행:", count)
    callback(count)
    print("함수 종료:", count)


callback(3)
```

## 재귀 함수로 합계 구하기

`start`부터 `end`까지의 수를 더합니다. `end`가 `start`보다 작아지면 더할 수가 없으므로 0을 반환합니다.

```python
def add_numbers(start, end):
    if end < start:
        return 0

    return end + add_numbers(start, end - 1)


print(add_numbers(1, 10))  # 55
```

## 공식을 이용해 합계 구하기

연속된 수의 합은 공식을 이용해 계산할 수도 있습니다.

**합계 = (첫 번째 수 + 마지막 수) × 항의 개수 ÷ 2**

```python
def add_numbers(start, end):
    count = end - start + 1
    total = (start + end) * count / 2
    print("합계:", total)


add_numbers(1, 100_000)
```

## 팩토리얼 계산하기

팩토리얼은 1부터 주어진 수까지 모두 곱한 값입니다. 예를 들어 `5!`는 `5 × 4 × 3 × 2 × 1`입니다.

```python
def factorial(n):
    if n <= 1:
        return 1

    return n * factorial(n - 1)


print(factorial(5))  # 120
```

## 재귀 함수로 카운트다운하기

```python
def countdown(n):
    if n <= 0:
        print("발사!")
        return

    print(n)
    countdown(n - 1)


countdown(5)
```

## 반복문으로 카운트다운하기

```python
def countdown(n):
    for number in range(n, 0, -1):
        print(number)

    print("발사!")


countdown(5)
```

## 재귀 함수로 별 출력하기

재귀 호출이 끝난 뒤 별을 출력하면, 별의 개수가 한 줄씩 늘어납니다.

```python
def print_stars(n):
    if n <= 0:
        return

    print_stars(n - 1)
    print("*" * n)


print_stars(5)
```

## 구구단 출력하기

중첩 반복문을 사용해 2단부터 9단까지 출력합니다.

```python
def print_multiplication_table():
    for dan in range(2, 10):
        for number in range(1, 10):
            print(f"{dan} × {number} = {dan * number}")
        print()


print_multiplication_table()
```

## 재귀 함수로 거듭제곱 계산하기

`base`를 `exponent`번 곱합니다. 지수가 0이면 결과는 1입니다.

```python
def power(base, exponent):
    if exponent == 0:
        return 1

    return base * power(base, exponent - 1)


print(power(2, 4))  # 16
```

## 재귀 함수로 리스트의 합계 구하기

리스트의 마지막 원소를 더하고, 남은 원소의 합계를 재귀적으로 계산합니다.

```python
def array_sum(numbers, n):
    if n <= 0:
        return 0

    return numbers[n - 1] + array_sum(numbers, n - 1)


values = [1, 2, 3, 4, 5]
print(array_sum(values, len(values)))  # 15
```

## 정리

재귀 함수는 자기 자신을 호출해 문제를 작은 단계로 나눠 해결합니다. 기저 조건에 도달하면 호출을 멈춥니다. 같은 작업을 반복문으로도 표현할 수 있으므로, 문제에 맞는 방법을 선택하면 됩니다.