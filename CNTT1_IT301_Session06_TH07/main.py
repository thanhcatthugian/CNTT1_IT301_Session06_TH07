"""Chương trình menu dòng lệnh minigame Shopee. Chạy: python main.py"""
from lac_xu import make_turns, add_turn, unique_v1, unique_v2, count_turns, benchmark

SIZES = (2000, 4000, 8000)

def new_join(turns):
    try:
        id = input("Mã người dùng: ")
        new = add_turn(turns,id)
        print(f"Đã ghi lượt của {new:06d}. Tổng {len(turns)} lượt.")
    except ValueError as a:
        print(f"Lỗi: {a}")

def versions(turns):
    while True:
        try:
            choice = int(input("""1. Giải pháp 1  2. Giải pháp 2
Chọn giải pháp: """))
            match choice:
                case 1:
                    lst1 = unique_v1(turns)
                    detail = ", ".join(f"{i:06d}" for i in lst1)
                    print(f"{len(lst1)} người chơi: {detail}")
                    break
                case 2:
                    lst2 = unique_v2(turns)
                    data = ", ".join(f"{i:06d}" for i in lst2)
                    print(f"{len(lst2)} người chơi: {data}")
                    break
                case _:
                    print("Lựa chọn không hợp lệ.")
                    break
        except ValueError:
            print("Lựa chọn không hợp lệ.")

def own_plays(turns):
    try:
        id = input("Mã người dùng: ")
        plays = count_turns(turns,id)
        print(f"{int(id):06d} đã lắc {plays} lượt.")
    except ValueError as a:
        print(f"Lỗi: {a}")

def check_benchmark():
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    lst = benchmark(SIZES)
    for i in lst:
        print(f"{i[0]} | {i[1]} | {i[2]}")



def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SHOPEE - MINIGAME LẮC XU =====")
    print("1. Ghi lượt tham gia")
    print("2. Danh sách người chơi")
    print("3. Số lượt của một người")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    turns = make_turns()
    while True:
        show_menu()
        try:
            decision = int(input("Nhap lua chon: "))
            match decision:
                case 1:
                    new_join(turns)
                case 2:
                    versions(turns)
                case 3:
                    own_plays(turns)
                case 4:
                    check_benchmark()
                case 5:
                    print("Đã khóa minigame. Tạm biệt!")
                    break
                case _:
                    print("Lỗi: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError:
            print("Lỗi: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")



if __name__ == "__main__":
    main()
