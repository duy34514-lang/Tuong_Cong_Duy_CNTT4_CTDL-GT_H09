# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:** Trương Công Duy
- **Lớp:**
- **Link repository:**https://github.com/duy34514-lang/Tuong_Cong_Duy_CNTT4_CTDL-GT_H09
- **Hệ điều hành (Windows/macOS):**win 11
- **Phiên bản Python (gõ `python --version`):**Python 3.14.5

## 4.1. Phân tích độ phức tạp

| Hàm            | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                                                                 |
| -------------- | -------------------------------- | ----------------------------------------------------------------------------------------------- |
| tim_khach_tiem | O(n)                             | có một vòng lặp duyệt từ đầu đến cuối danh sách                                                 |
| loc_trung      | O(n)                             | lọc hết danh sách tìm mà bị trùng, mã bị trùng có thể ở cuối của danh sách                      |
| goi_het        | O(n^2)                           | mỗi lần gọi lại xóa đầu(pop(0)) vì thế các phần tự dồn sang trái gây duyệt lại mảng mỗi lần xóa |

## 4.2. Hàng khách tiêm chờ tiêm

> Chấm trực tiếp trên file vaxpoint/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch tiêm có nút Hoàn tác

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [x] huy_tiem
- [x] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [x] hoan_tac đẩy thao tác vào \_lam_lai
- [x] lam_lai
- [x] dat_tiem, huy_tiem xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file vaxpoint/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
(Ghi mã đã thử vào đây – xoá dòng này)

```

### b) Tên lỗi Python báo

```text
(Dán dòng lỗi cuối cùng vào đây – xoá dòng này)

```

### b) Nguyên nhân

(Viết 1-2 câu – xoá dòng này)
