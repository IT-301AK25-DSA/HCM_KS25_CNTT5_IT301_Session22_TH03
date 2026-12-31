"""Khung giờ đông chuyến của ứng dụng gọi xe Be: cửa sổ trượt k giờ, mỗi bước thêm một giờ và bỏ một giờ."""


def make_trips():
    """Có sẵn. Số chuyến xe mỗi giờ trong một ngày (phần tử đầu là giờ 0, phần tử cuối là giờ 23)."""
    return [40, 25, 15, 10, 20, 60, 180, 420, 510, 300, 220, 260, 340, 280, 210, 230, 310, 480, 510, 420, 300, 210, 130, 70]


def check_window(text, hours):
    """Có sẵn. Số giờ của khung là số nguyên từ 1 đến hours; trả int."""
    t = text.strip()
    if not t.isdigit() or not 1 <= int(t) <= hours:
        raise ValueError("Số giờ phải là số nguyên từ 1 đến %d" % hours)
    return int(t)


def window_sums(trips, k):
    """Tổng số chuyến của mọi khung k giờ liên tiếp (phần tử s là khung bắt đầu ở giờ s), tính bằng cửa sổ trượt. k không hợp lệ trả list rỗng."""
    n = len(trips)
    # k không hợp lệ thì không có khung nào
    if k <= 0 or k > n:
        return []

    # B1: tính tổng của khung đầu tiên (k giờ đầu)
    total = sum(trips[:k])
    ket_qua = [total]

    # B2-B4: trượt cửa sổ sang phải, mỗi bước thêm một giờ và bỏ một giờ
    for start in range(1, n - k + 1):
        total = total + trips[start + k - 1] - trips[start - 1]
        ket_qua.append(total)

    return ket_qua


def busiest(trips, k):
    """Khung k giờ đông nhất: trả (giờ bắt đầu, tổng số chuyến); nhiều khung bằng nhau thì chọn khung SỚM nhất. Không có khung nào trả None."""
    sums = window_sums(trips, k)
    # Không có khung nào
    if len(sums) == 0:
        return None

    best_start = 0
    best_total = sums[0]
    for start in range(1, len(sums)):
        # Chỉ đổi khi tổng lớn hơn hẳn, bằng nhau thì giữ khung sớm nhất
        if sums[start] > best_total:
            best_total = sums[start]
            best_start = start
    return best_start, best_total


def quietest(trips, k):
    """Khung k giờ vắng nhất: trả (giờ bắt đầu, tổng số chuyến); bằng nhau thì chọn khung SỚM nhất. Không có khung nào trả None."""
    sums = window_sums(trips, k)
    # Không có khung nào
    if len(sums) == 0:
        return None

    best_start = 0
    best_total = sums[0]
    for start in range(1, len(sums)):
        # Chỉ đổi khi tổng nhỏ hơn hẳn, bằng nhau thì giữ khung sớm nhất
        if sums[start] < best_total:
            best_total = sums[start]
            best_start = start
    return best_start, best_total


def moving_average(trips, k):
    """Trung bình trượt k giờ: list số thực làm tròn 1 chữ số thập phân, mỗi phần tử ứng với một khung."""
    sums = window_sums(trips, k)
    ket_qua = []
    for total in sums:
        ket_qua.append(round(total / k, 1))
    return ket_qua
