# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:** Trương Công Duy
- **Lớp:** CNTT4
- **Link repository:** https://github.com/duy34514-lang/Tuong_Cong_Duy_CNTT4_CTDL-GT_H09
- **Hệ điều hành (Windows/macOS):** Windows 11
- **Phiên bản Python (gõ `python --version`):** Python 3.14.5
  -- link trò chuyện với AI: https://share.gemini.google/VWbuoZLN2obi

## 4.6. Khách tiêm rời hàng chờ

> Chấm trực tiếp trên file `vaxpoint/hang_doi.py` (phương thức `roi_hang`).

- [x] `roi_hang`

## 4.7. Kiểm thử `roi_hang` với pytest

> Hai hàm test chấm trực tiếp trên file `vaxpoint/test_roi_hang.py`.

### Kết quả chạy `python -m pytest -q test_roi_hang.py`

```text
..                                                                                                                                                  [100%]
2 passed in 0.02s
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy `python kiem_chung.py`

```text
TH1. Hàng rỗng, gọi roi_hang("VX-111")
   roi_hang trả None; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có VX-111, khách tiêm đó rời hàng
   roi_hang trả None; to_list() = ['VX-111']; size() = 0; head is None: False; tail is None: False
TH3. Hàng VX-111, VX-222, VX-333; khách tiêm cuối rời hàng, sau đó thêm VX-444
   roi_hang trả None; to_list() = ['VX-111', 'VX-222', 'VX-333']; size() = 0; head is None: False; tail is None: False
   Sau khi thêm VX-444: to_list() = ['VX-111', 'VX-222', 'VX-333', 'VX-444']; size() = 0; head is None: False; tail is None: False
TH4. Hàng VX-111, VX-222; gọi roi_hang("VX-999") (không có trong hàng)
   roi_hang trả None; to_list() = ['VX-111', 'VX-222']; size() = 0; head is None: False; tail is None: False
```

| Trường hợp                                                  | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai                                                                                                                                                                                         |
| ----------------------------------------------------------- | ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| TH1. Hàng rỗng                                              | Sai                     | `roi_hang` trả về `None` thay vì `False`.                                                                                                                                                                |
| TH2. Hàng chỉ có 1 khách tiêm, khách tiêm đó rời hàng       | Sai                     | `roi_hang` trả về `None` thay vì `True`; chưa gỡ `VX-111` nên `to_list()` vẫn còn `['VX-111']`, `head` và `tail` chưa về `None`; `size()` bằng `0` do `enqueue` thiếu `self._size += 1`.                 |
| TH3. Khách tiêm cuối rời hàng, sau đó thêm 1 khách tiêm mới | Sai                     | `roi_hang` trả về `None` thay vì `True`; chưa gỡ `VX-333` nên sau khi thêm `VX-444` hàng còn 4 phần tử thay vì `['VX-111', 'VX-222', 'VX-444']`; `size()` bằng `0` do `enqueue` thiếu `self._size += 1`. |
| TH4. Mã tiêm chủng không có trong hàng                      | Sai                     | `roi_hang` trả về `None` thay vì `False`; `size()` bằng `0` thay vì `2` do `enqueue` thiếu `self._size += 1`.                                                                                            |

### b) Độ phức tạp của `roi_hang`

| Bước                                                   | Độ phức tạp (xấu nhất) | Lý do (một câu)                                                                                                           |
| ------------------------------------------------------ | ---------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| Tìm node có giá trị`value`                             | O(n)                   | Trong trường hợp xấu nhất (node ở cuối hàng hoặc không tồn tại), phải duyệt tuần tự qua toàn bộ n node từ`head`.          |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1)                   | Chỉ cần cập nhật một số cố định tham chiếu con trỏ (`prev.next`, cùng `head`/`tail` nếu ở biên) và giảm `_size` đi 1.\*\* |

Không giảm, vì độ phức tạp tổng thể vẫn là O(n). Tham số truyền vào của `roi_hang(value)` là giá trị cần tìm chứ không phải tham chiếu trực tiếp đến node, nên vẫn phải duyệt tuyến tính O(n) để tìm node đó; danh sách liên kết đôi chỉ giúp thao tác gỡ node đạt O(1) khi đã biết sẵn node.
