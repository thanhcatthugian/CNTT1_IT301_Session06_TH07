"""Nghiệp vụ lọc người chơi minigame "Lắc xu" của Shopee.

Mỗi lượt tham gia ghi mã người dùng là số nguyên từ 0 đến MAX_ID (người dùng có thể lắc nhiều lần).
Danh sách lượt tham gia là list số nguyên theo thứ tự thời gian. Không dùng dict, set.
"""
import timeit

MAX_ID = 999999
SAMPLE = [100245, 532001, 100245, 777777, 532001, 100245, 3, 888120]


def make_turns():
    """Có sẵn. Trả về bản sao các lượt mẫu."""
    return SAMPLE[:]


def make_big_turns(n):
    """Có sẵn. n lượt giả lập, khoảng một nửa là người chơi lặp lại."""
    return [(k * 7919) % (n // 2 + 1) * 37 % (MAX_ID + 1) for k in range(n)]


def add_turn(turns, text):
    """Ghi một lượt; mã là số nguyên 0..MAX_ID (gõ đủ 6 chữ số hoặc ít hơn), sai báo ValueError("Mã người dùng phải là số từ 0 đến 999999")."""
    try:
        id = int(text)
    except ValueError:
        raise ValueError("Mã người dùng phải là số từ 0 đến 999999")
    if not(0<=id<=999999):
        raise ValueError("Mã người dùng phải là số từ 0 đến 999999")
    else:
        turns.append(id)
    return id


def unique_v1(turns):
    """Giải pháp 1. List mã người chơi, mỗi người một lần, theo thứ tự lượt đầu tiên của họ; không làm đổi turns."""
    lst = []
    for i in turns:
        if i not in lst:
            lst.append(i)
    return lst


def unique_v2(turns):
    """Giải pháp 2: cùng kết quả với giải pháp 1, cách làm khác, nhanh hơn rõ rệt; 300.000 lượt trong 1 giây. Không dùng dict, set."""
    lst = []
    val = None
    sorted_lst = sorted((turns[i],i )for i in range(len(turns)))
    for i in range(len(sorted_lst)):
        current,index = sorted_lst[i]
        if val!=current:
            lst.append((index,current))
            val = current
    lst.sort()
    return [current for index,current in lst]


def count_turns(turns, user):
    """Số lượt của một mã."""
    count = 0
    try:
        id = int(user)
    except ValueError:
        raise ValueError("Mã người dùng phải là số từ 0 đến 999999")
    if not(0<=id<=999999):
        raise ValueError("Mã người dùng phải là số từ 0 đến 999999")
    else:
        for i in turns:
            if i==id:
                count+=1
    return count


def benchmark(sizes, number=1):
    """Với từng n trong sizes, trên make_big_turns(n): đo bằng timeit một lần mỗi giải pháp (ms). Trả về list bộ (n, ms 1, ms 2)."""
    rows = []
    for i in sizes:
        secs_v1 = timeit.timeit(
            lambda: unique_v1(make_big_turns(i)),
            number=number
        )
        secs_v2 = timeit.timeit(
            lambda: unique_v2(make_big_turns(i)),
            number=number
        )
        milisecs_v1 = round(secs_v1*1000/number,3)
        milisecs_v2 = round(secs_v2*1000/number,3)
        rows.append((i,milisecs_v1,milisecs_v2))
    return rows
