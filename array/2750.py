N = int(input()) # 몇 개 입력받을지
M = []

for i in range(N):
    M.append(int(input())) # 입력 된 값 저장

# 1. sorted 함수 사용
M = sorted(M) # 오름차순으로 정렬
for i in range(len(M)):
    print(M[i])

# 2. 버블 정렬
# for i in range(len(M)):
#     for j in range(len(M)):
#         if M[i] < M[j]:
#             M[i], M[j] = M[j], M[i]

# for n in M:
#     print(n)

# 3. 삽입 정렬
# for i in range(1, len(M)):
#     while (i>0) & (M[i]<M[i-1]):
#         M[i], M[i-1] = M[i-1], M[i]

#         i -= 1

# for n in M:
#     print(n)