# Phân tích lỗi: số cách đi trò chơi "Lì xì"

## 1. Liệt kê tay; giá trị đúng của cơ sở

| Số ô | Các cách đi | Số cách |
|---|---|---|
| 2 | 2| 1-1 và 2|
| 3 | 3| 1-1-1, 2-1, 1-2|
| 4 | 5| 1-1-1-1, 2-1-1, 2-2, 1-2-1, 1-1-2|

Cơ sở đúng:
route_count(0) và route_count(1) đều bằng 1
## 2. Ba câu hỏi kiểm tra (mã hiện tại); cells âm
cơ sở sai
Ghép kết quả: route_count(cells-1) + route_count(cells-2) là đúng với bản đồ từ 2 ô trở lên, vì lượt đầu tiên hoặc đi 1 ô hoặc 2 ô.
Tiến về cơ sở: đúng, vì cells giảm mỗi lần gọi.
## 3. Cây lời gọi route_count(5)
route_count(5) = route_count(4) + route_count(3)

route_count(4) = route_count(3) + route_count(2) | route_count(3) = route_count(2) + route_count(1)

route_count(3) = route_count(2) + route_count(1) | route_count(2) = route_count(1) + route_count(0) | route_count(2) = route_count(1) + route_count(0)| route_count(1)

route_count(2) = route_count(1) + route_count(0)


## 4. Số lời gọi đo được

| n | Số lời gọi |
|---|---|
| 10 | 177|
| 20 | 21891|
| 25 | 242785|

Vì sao bản đồ 40 ô đứng yên:
Với n = 10, 20, 40 thì số lời gọi tăng rất nhanh theo hàm mũ, nên với 40 ô thì số lời gọi lên tới hàng trăm triệu, và chương trình đứng yên.
## 5. Cách cải thiện đã chọn; số lần tính với 80 ô; Big-O
Ghi nhớ bằng @lru_cache(maxsize=None): mỗi giá trị chỉ tính một lần. Sau khi sửa, route_count(80) tính thật khoảng 81 lần, Big-O thời gian O(n).
Vòng lặp từ 0 lên: giữ hai biến a, b cho hai bài toán nhỏ liền trước, Big-O thời gian O(n), bộ nhớ O(1).
## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| 0| 1| 1|
| 4| 5| 5|
|-1| 0| 0|
