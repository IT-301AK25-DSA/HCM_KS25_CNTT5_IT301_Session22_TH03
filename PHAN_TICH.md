# Phân tích và thiết kế: khung giờ đông chuyến của Be

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem số chuyến từng giờ | Lựa chọn `1` (không nhập thêm) | Mỗi giờ một dòng `<giờ>h: <số> chuyến` (giờ 0 đến 23), cuối cùng `Có <n> giờ` | Không có lỗi dữ liệu |
| 2. Khung giờ đông nhất | Lựa chọn `2`, `Số giờ của khung` (chuỗi số nguyên) | `Đông nhất: <s>h-<s+k-1>h, <tổng> chuyến` | `k` không phải số nguyên trong `1..n`: `Lỗi: Số giờ phải là số nguyên từ 1 đến <n>`. Bằng nhau chọn khung sớm nhất. Hàm nhận `k` không hợp lệ trả `None` |
| 3. Khung giờ vắng nhất | Lựa chọn `3`, `Số giờ của khung` | `Vắng nhất: <s>h-<s+k-1>h, <tổng> chuyến` | Cùng lỗi như chức năng 2; bằng nhau chọn khung sớm nhất; hàm nhận `k` không hợp lệ trả `None` |
| 4. Trung bình trượt | Lựa chọn `4`, `Số giờ của khung` | `Trung bình trượt <k> giờ (<m> khung): <các giá trị, 1 chữ số thập phân, cách nhau một dấu cách>` | Cùng lỗi như chức năng 2; hàm nhận `k` không hợp lệ trả list rỗng |
| 5. Thoát | Lựa chọn `5` | `Tạm biệt!` rồi kết thúc | Không có |
| Lựa chọn khác | Chuỗi không phải `1`..`5` | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` (không in `Lỗi:`) |

Các bẫy dữ liệu:

- **Bẫy 1 — Bằng nhau chọn khung sớm nhất:** `k = 1`, giờ 8 và giờ 18 cùng 510 chuyến, kết quả là `8h-8h` (và vắng nhất `2h-2h`, 15 chuyến). Với `k = 3`, vắng nhất là `2h-4h` (15 + 10 + 20 = 45).
- **Bẫy 2 — Khung một giờ, khung cả ngày:** `k = 1` có 24 khung; `k = 24` có đúng 1 khung `0h-23h` với tổng 5550, trung bình `5550 / 24 = 231.25` làm tròn 1 chữ số là `231.2`.
- **Bẫy 3 — Số giờ không hợp lệ:** `0`, `25`, chữ, số âm bị `check_window` chặn ở menu (`Lỗi: Số giờ phải là số nguyên từ 1 đến 24`). Các hàm nghiệp vụ với `k <= 0` hoặc `k > n` (hoặc `trips` rỗng) trả list rỗng / `None`, không lỗi chỉ số.
- **Bẫy 4 — Không đổi dữ liệu gốc:** `window_sums` chỉ đọc `trips`, không sửa; các hàm khác cũng chỉ đọc.
- **Bẫy 5 — Dữ liệu lớn:** 300.000 giờ, khung 100.000 giờ: `window_sums` dùng cửa sổ trượt, mỗi bước chỉ cộng thêm một giờ và trừ một giờ, không cộng lại cả khung.

## 2. Luồng chương trình

1. Tạo `trips = make_trips()` (24 giờ).
2. Lặp vô hạn:
   - In menu chính.
   - Nhập lựa chọn (bỏ khoảng trắng hai đầu).
   - Nếu `1`: duyệt `trips`, in `giờh: số chuyến`, rồi `Có 24 giờ`.
   - Nếu `2`: trong `try/except ValueError`, `k = check_window(input(...), len(trips))`; gọi `busiest(trips, k)`; in `Đông nhất: span(start, k), tổng chuyến`.
   - Nếu `3`: tương tự với `quietest`.
   - Nếu `4`: trong `try/except ValueError`, `k = check_window(...)`; `moving_average(trips, k)`; in tiêu đề kèm số khung `len(avg_list)` và các giá trị định dạng `%.1f` cách nhau một dấu cách.
   - Nếu `5`: in `Tạm biệt!` và dừng.
   - Ngược lại: in thông báo lựa chọn không hợp lệ.

## 3. Các bước, lưu đồ của window_sums; chạy tay k = 3

Các bước của `window_sums(trips, k)`:

- **B1.** `n = len(trips)`. Nếu `k <= 0` hoặc `k > n` thì trả `[]`.
- **B2.** Tính tổng khung đầu tiên: `total = sum(trips[:k])`; `ket_qua = [total]`.
- **B3.** Với mỗi `start` từ `1` đến `n - k`: thêm giờ mới vào bên phải `trips[start + k - 1]`, bỏ giờ cũ bên trái `trips[start - 1]`: `total = total + trips[start + k - 1] - trips[start - 1]`; `ket_qua.append(total)`.
- **B4.** Trả `ket_qua`.

Lưu đồ (dạng chữ):

```text
        Bắt đầu
           |
      n = len(trips)
           |
   k <= 0 hoặc k > n ? --Đúng--> Trả [] --> Kết thúc
           | Sai
   total = tổng trips[0..k-1]; ket_qua = [total]
           |
      start = 1
           |
   start <= n - k ? --Sai--> Trả ket_qua --> Kết thúc
           | Đúng
   total = total + trips[start+k-1] - trips[start-1]
   ket_qua.append(total)
   start = start + 1
           |
           +--> quay lại kiểm tra start <= n - k
```

Chạy tay `k = 3` với 5 khung đầu (dữ liệu mẫu):

| Khung | Giờ thêm vào | Giờ bỏ ra | Tổng |
|---|---|---|---|
| 0h-2h | Khởi tạo: 0h, 1h, 2h (40 + 25 + 15) | — | 80 |
| 1h-3h | 3h = 10 | 0h = 40 | 80 + 10 - 40 = 50 |
| 2h-4h | 4h = 20 | 1h = 25 | 50 + 20 - 25 = 45 |
| 3h-5h | 5h = 60 | 2h = 15 | 45 + 60 - 15 = 90 |
| 4h-6h | 6h = 180 | 3h = 10 | 90 + 180 - 10 = 260 |

## 4. Số khung; dấu so sánh trong busiest

- Với `n` giờ và khung `k` giờ (`1 <= k <= n`), giờ bắt đầu `s` chạy từ `0` đến `n - k`, nên số khung là `n - k + 1`. Ví dụ `n = 24`: `k = 1` có 24 khung; `k = 3` có 22 khung; `k = 24` có 1 khung.
- Nếu `k > n` thì `s = 0` đã có giờ cuối `0 + k - 1 = k - 1 > n - 1`, vượt quá dữ liệu, nên không có khung nào (hàm trả list rỗng / `None`). Tương tự `k <= 0` cũng không có khung hợp lệ.
- Trong `busiest` phải dùng `>` (không dùng `>=`): khởi tạo khung 0 là kỷ lục; khi duyệt `s` từ 1 đến cuối, chỉ cập nhật khi `sums[s] > best_total`. Nếu bằng nhau (`==`) thì giữ nguyên kỷ lục cũ, mà vì duyệt từ trái sang phải nên kỷ lục cũ luôn là khung sớm hơn. Ví dụ `k = 1`: giờ 8 có 510, đặt kỷ lục `(8, 510)`; tới giờ 18 cũng 510 nhưng `510 > 510` là sai nên không đổi, kết quả `8h-8h`. Nếu dùng `>=` thì giờ 18 sẽ thay giờ 8, ra khung muộn hơn — đúng lỗi của bản cũ. `quietest` tương tự nhưng dùng `<`.

## 5. Số phép cộng và Big-O

Với `n = 300.000`, `k = 100.000`, số khung là `300.000 - 100.000 + 1 = 200.001`.

- **Bản cũ (cộng lại từng khung):** mỗi khung cộng `k = 100.000` số (tương đương `k - 1 = 99.999` phép cộng nếu đã lấy phần tử đầu làm mốc). Tổng xấp xỉ `200.001 × 100.000 = 20.000.100.000` phép cộng (khoảng 20 tỷ; nếu tính `k - 1` phép cộng mỗi khung là `19.999.899.999` phép cộng). Thời gian O((n - k + 1) × k) ≈ O(n × k), xấu nhất O(n²).
- **Bản mới (cửa sổ trượt):** khung đầu tốn `k - 1 = 99.999` phép cộng; mỗi khung sau tốn đúng 1 phép cộng và 1 phép trừ. Tổng phép cộng = `99.999 + 200.000 = 299.999` (khoảng n), nhanh hơn khoảng 66.667 lần.
- **Big-O:** `window_sums` O(n) thời gian (mỗi giờ vào/ra cửa sổ một lần), bộ nhớ O(n - k + 1) để chứa kết quả; `busiest`, `quietest`, `moving_average` cũng O(n) thời gian (dựa trên `window_sums`), bộ nhớ O(n - k + 1). Bản cũ O(n × k) thời gian, O(n - k + 1) bộ nhớ.
