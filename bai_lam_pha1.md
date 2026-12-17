# BÀI LÀM PHA 1 – HACKATHON 01

* **Mã đề:** 10
* **Họ tên:** Nguyễn Thế Long
* \*\*Lớp:\*\*KS25-HN-CNTT2
* **Link repository: <https://github.com/LongNguyenn890/HN-K25-CNTT2_CTDL-GT_H01>**
* \*\*Hệ điều hành (Windows/macOS):\*\*Windows
* **Phiên bản Python (gõ** `python --version`): 1.15.3

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|----|----|----|
| tim_may | O(n) | Nếu giá trị cần tìm ở cuối mảng hoặc không có thì phải duyệt toàn bộ mảng |
| loc_trung | O(n^2) | Vì phải duyệt toàn bộ phần tử ở ds_may nếu ở cuối và phải duyệt toàn bộ ket_qua để tìm kiếm giá trị trùng nếu giá trị trùng ở cuối danh sách |
| goi_het | O(n) | phải duyệt toàn bộ các phần tử trong danh sách |

## 4.2. Hàng máy chờ kiểm tra

> Chấm trực tiếp trên file phonedoc/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch bảo hành có nút Hoàn tác

> Chấm trực tiếp trên file phonedoc/lich_bao_hanh.py.

- [x] huy_bao_hanh
- [x] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file phonedoc/lich_bao_hanh.py.

- [x] hoan_tac đẩy thao tác vào _lam_lai
- [x] lam_lai
- [x] dat_bao_hanh, huy_bao_hanh xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file phonedoc/de_quy.py.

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