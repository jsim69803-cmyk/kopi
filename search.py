def seq_search(arr, target):
    position = -1
    size = len(arr)

    print("=== 순차 검색 ===")

    for i in range(size):
        if arr[i] == target:
            position = i
            print(position)
            break
        elif arr[i] > target:
            print(position)
            break

    return position


data = [1, 43, 5, 17, 9]

target = input("찾고자 하는 값을 입력하세요: ")
target = int(target)  # 입력된 값을 정수로 변환

position = seq_search(data, target)

if position == -1:
    print("찾는 값이 없습니다.")
else:
    print(f"찾는 값은 index[{position}]에 있습니다.")