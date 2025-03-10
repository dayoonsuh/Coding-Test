
n= int(input())
classroom = [[0 for _ in range(n)] for _ in range(n)]
students = [list(map(int, input().split())) for _ in range(n**2)]


for o in range(n**2):
    student = students[o]
    tmp = []
    for i in range(n):
        for j in range(n):
            if classroom[i][j] == 0:
                likes = 0
                blank = 0
                for dx, dy in [(0,1), (1,0), (-1,0), (0,-1)]:
                    nx = i + dx
                    ny = j + dy
                    if nx<0 or ny<0 or nx>=n or ny>=n:
                        continue

                    if classroom[nx][ny] == 0:
                        blank += 1
                    elif classroom[nx][ny] in student[1:]:
                        likes += 1
                tmp.append([likes, blank, i, j])
                # print(f"{student[0]}- likes: {likes}, blank: {blank}")

    tmp.sort(key=lambda x: (x[0], x[1], x[2], x[3]), reverse=True)

    classroom[tmp[0][2]][tmp[0][3]] = student[0]

answer = 0
students.sort()

for i in range(n):
    for j in range(n):
        ppl = 0
        st = classroom[i][j]
        for dx, dy in [(0,1), (1,0), (-1,0), (0,-1)]:
            nx = i + dx
            ny = j + dy
            if nx < 0 or ny < 0 or nx >= n or ny >= n:
                continue
            if classroom[nx][ny] in students[st-1]:
                ppl += 1

        if ppl:
            answer += 10**(ppl-1)

print(answer)
