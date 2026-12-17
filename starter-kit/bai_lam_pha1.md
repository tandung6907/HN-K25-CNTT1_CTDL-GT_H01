# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên:*Nguyễn Tấn Dũng*
- **Lớp:*KS25-CNTT1*
- **Link repository:*https://github.com/tandung6907/HN-K25-CNTT1_CTDL-GT_H01*
- **Hệ điều hành (Windows/macOS):*Windows*
- **Phiên bản Python (gõ `python --version`):*Python 3.14.6*


## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_may | O(n) | Duyệt lần lượt tối đa n máy trong danh sách để so mã bảo hành. |
| loc_trung | O(n²) | Với mỗi máy, phép `not in ket_qua` quét list kết quả có thể dài tới n phần tử. |
| goi_het | O(n²) | Vòng lặp chạy n lần và mỗi lần `pop(0)` phải dịch các phần tử còn lại của list. |

## 4.2. Hàng máy chờ kiểm tra

> Chấm trực tiếp trên file phonedoc/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [X] enqueue
- [X] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [X] size

## 4.3. Lịch bảo hành có nút Hoàn tác

> Chấm trực tiếp trên file phonedoc/lich_bao_hanh.py.

- [X] huy_bao_hanh
- [X] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file phonedoc/lich_bao_hanh.py.

- [X] hoan_tac đẩy thao tác vào _lam_lai
- [X] lam_lai
- [X] dat_bao_hanh, huy_bao_hanh xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file phonedoc/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
def la_doi_xung(ma):
    if len(ma) == 1:
        return True
    if ma[0] != ma[-1]:
        return False
    return la_doi_xung(ma[1:-1])
```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range
```

### b) Nguyên nhân

Điều kiện dừng chỉ đúng khi chuỗi còn đúng 1 ký tự. Mã đối xứng độ dài chẵn (ví dụ `"AA"`) bị cắt hai đầu đến chuỗi rỗng `""`, rồi vẫn lấy `ma[0]` nên Python báo IndexError. Đã sửa thành `len(ma) <= 1`.
