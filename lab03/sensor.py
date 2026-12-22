porog = float(input())
n = int(input())

cnt_all = 0
cnt_err = 0
cnt_over = 0
cnt_ok = 0
sum_ok = 0.0
max_ok = None

for i in range(n):
    s = input().strip()
    cnt_all = cnt_all + 1

    if s == "error":
        cnt_err = cnt_err + 1
        continue

    temp = float(s)

    if temp > porog:
        cnt_over = cnt_over + 1

    cnt_ok = cnt_ok + 1
    sum_ok = sum_ok + temp

    if max_ok is None or temp > max_ok:
        max_ok = temp

print(cnt_all)
print(cnt_err)
print(cnt_over)

if cnt_ok > 0:
    print(f"{max_ok:.1f}")
    print(f"{sum_ok / cnt_ok:.1f}")
else:
    print("0.0")
    print("0.0")
