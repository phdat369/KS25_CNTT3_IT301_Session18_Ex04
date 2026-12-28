
# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng                   | Dữ liệu nhập (kiểu)                       | Kết quả in ra khi hợp lệ                                                                      | Thông báo trong các bẫy                                                        |
| ----------------------------- | --------------------------------------------- | ------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| 1. Xem thứ tự lên máy bay | Không cần nhập dữ liệu                   | In danh sách khách theo thứ tự ưu tiên: nhóm, hàng ghế giảm dần, chữ ghế tăng dần. | Nếu danh sách rỗng: `Không còn khách chờ`                                 |
| 2. Check-in hành khách      | Mã vé (str), nhóm (str), ghế (str)        | Thêm khách vào danh sách chờ sau khi kiểm tra hợp lệ. In `Đã check-in VJ1007`.        | Mã vé sai: `Mã vé phải có dạng VJ và 4 chữ số`                         |
| 2. Check-in hành khách      | Mã vé (str)                                 | Mã vé được chuẩn hóa thành chữ hoa.                                                      | Mã vé đã tồn tại: `Hành khách đã check-in: <mã>`                      |
| 2. Check-in hành khách      | Nhóm (str)                                   | Chuẩn hóa nhóm thành một trong ba giá trị: Hỗ trợ đặc biệt, SkyBoss, Thường.        | Nhóm sai: `Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường` |
| 2. Check-in hành khách      | Ghế (str)                                    | Chuẩn hóa ghế thành chữ hoa, ví dụ `25d` thành `25D`.                                 | Ghế sai: `Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F`                 |
| 2. Check-in hành khách      | Ghế (str)                                    | Thêm khách nếu ghế chưa có người sử dụng.                                               | Ghế trùng: `Ghế <ghế> đã có người`                                      |
| 3. Mời khách lên máy bay  | Số khách muốn mời (str, chuyển sang int) | Xóa k khách đầu danh sách chờ và in `Mời lên máy bay: VJ1004, VJ1002`.                | Số khách sai: `Số khách phải từ 1 đến <n>`                               |
| 4. Thoát                     | Lựa chọn kiểu str                          | Kết thúc chương trình.                                                                       | Không có.                                                                        |

### Các trường hợp dữ liệu biên cần kiểm tra

- Mã vé `VJ1001` và `vj1001`: hợp lệ và được chuẩn hóa thành `VJ1001`
- Mã vé `VJ123`, `VJ12345`, `AB1234`, `VJ12AB`: không hợp lệ
- Nhóm `thường`, `THƯỜNG`, `SkyBoss`, `skyboss`: hợp lệ và được chuẩn hóa
- Nhóm `VIP`, `Economy`, chuỗi rỗng: không hợp lệ.
- Ghế `31F`, `25d`, `1A`, `40F`: hợp lệ.
- Ghế `0A`, `41A`, `31G`, `3AA`, `A31`: không hợp lệ.
- Ghế `31f` và `31F`: được xem là cùng một ghế.
- Mã vé đã tồn tại: không được check-in lần thứ hai.
- Ghế đã có người: không được check-in thêm khách vào ghế đó.
- Số khách muốn mời bằng 0: không hợp lệ.
- Số khách muốn mời lớn hơn số khách chờ: không hợp lệ.
- Số khách nhập bằng chữ: không hợp lệ.
- Mời toàn bộ khách đang chờ: danh sách trở thành rỗng.
- Xem danh sách nhiều lần: danh sách check-in gốc không bị thay đổi.

---

## 2. Luồng chương trình

### 2.1. Khởi tạo chương trình

1. Gọi `make_passengers()` để tạo danh sách 6 khách mẫu.
2. Mỗi khách gồm:
   - Mã vé.
   - Nhóm hành khách.
   - Ghế ngồi.
3. Hiển thị menu chính.

### 2.2. Chức năng 1 – Xem thứ tự lên máy bay

1. Kiểm tra danh sách khách chờ.
2. Nếu danh sách rỗng:
   - In `Không còn khách chờ`.
3. Nếu có khách:
   - Tạo bản sao danh sách khách.
   - Sử dụng Insertion Sort để sắp xếp bản sao.
   - Áp dụng ba tiêu chí:
     - Nhóm ưu tiên tăng dần.
     - Hàng ghế giảm dần.
     - Chữ ghế tăng dần.
4. In danh sách theo thứ tự đã sắp xếp.
5. Không thay đổi danh sách check-in gốc.
6. Quay lại menu chính.

### 2.3. Chức năng 2 – Check-in hành khách

1. Nhập mã vé.
2. Chuẩn hóa mã vé thành chữ hoa và bỏ khoảng trắng đầu, cuối.
3. Kiểm tra mã vé có đúng định dạng `VJ` và 4 chữ số hay không.
4. Kiểm tra mã vé đã tồn tại trong danh sách chưa.
5. Nhập nhóm hành khách.
6. Chuẩn hóa nhóm và kiểm tra thuộc một trong ba nhóm:
   - Hỗ trợ đặc biệt.
   - SkyBoss.
   - Thường.
7. Nhập số ghế.
8. Chuẩn hóa ghế thành chữ hoa.
9. Kiểm tra ghế gồm hàng từ 1 đến 40 và chữ từ A đến F.
10. Kiểm tra ghế đã có người sử dụng chưa.
11. Nếu tất cả dữ liệu hợp lệ:
    - Tạo khách mới.
    - Thêm vào danh sách chờ.
    - In `Đã check-in VJ1007`.
12. Nếu dữ liệu không hợp lệ:
    - In thông báo lỗi tương ứng.
    - Không thêm khách vào danh sách.
13. Quay lại menu chính.

### 2.4. Chức năng 3 – Mời khách lên máy bay

1. Tạo bản sao danh sách khách chờ và sắp xếp theo Insertion Sort.
2. Tính số khách hiện có là n.
3. Nhập số khách muốn mời k.
4. Kiểm tra:
   - k phải là số nguyên.
   - k phải lớn hơn hoặc bằng 1.
   - k không được lớn hơn n.
5. Nếu không hợp lệ:
   - In `Số khách phải từ 1 đến <n>`.
   - Không xóa khách nào.
6. Nếu hợp lệ:
   - Lấy k khách đầu tiên theo thứ tự đã sắp xếp.
   - In danh sách mã vé được mời.
   - Xóa những khách đó khỏi danh sách chờ gốc.
7. Quay lại menu chính.

### 2.5. Chức năng 4 – Thoát

- Kết thúc vòng lặp menu.
- Kết thúc chương trình.

### 2.6. Mã giả tổng quát

```text
BẮT ĐẦU

    passengers = make_passengers()

    LẶP VÔ HẠN:
        Hiển thị menu chính
        Nhập lựa chọn

        NẾU lựa chọn = 1:
            NẾU danh sách rỗng:
                In "Không còn khách chờ"
            NGƯỢC LẠI:
                Sao chép danh sách
                Insertion Sort danh sách sao chép
                In danh sách đã sắp xếp

        NẾU lựa chọn = 2:
            Nhập mã vé, nhóm, ghế
            Kiểm tra và chuẩn hóa dữ liệu
            Nếu hợp lệ:
                Thêm khách vào danh sách
                In thông báo thành công
            Nếu không hợp lệ:
                In lỗi

        NẾU lựa chọn = 3:
            Sắp xếp bản sao danh sách
            Nhập số khách k
            Kiểm tra k
            Nếu hợp lệ:
                In mã vé của k khách đầu tiên
                Xóa k khách khỏi danh sách gốc
            Nếu không hợp lệ:
                In lỗi

        NẾU lựa chọn = 4:
            THOÁT

        NẾU lựa chọn không hợp lệ:
            In thông báo lựa chọn không hợp lệ

KẾT THÚC
```

---

## 3. Khóa so sánh ba tiêu chí

### 3.1. Xác định thứ tự ưu tiên

Đề bài yêu cầu sắp xếp theo ba tiêu chí:

| Tiêu chí         | Thứ tự   | Ý nghĩa                                                            |
| ------------------ | ---------- | -------------------------------------------------------------------- |
| Nhóm hành khách | Tăng dần | Hỗ trợ đặc biệt trước, SkyBoss thứ hai, Thường cuối cùng |
| Hàng ghế         | Giảm dần | Hàng 40 trước hàng 39, hàng 39 trước hàng 38...              |
| Chữ ghế          | Tăng dần | A trước B, B trước C... F                                        |

### 3.2. Chuyển nhóm thành giá trị ưu tiên

Để dễ so sánh, sử dụng một bảng ánh xạ:

| Nhóm                | Giá trị ưu tiên |
| -------------------- | ------------------: |
| Hỗ trợ đặc biệt |                   0 |
| SkyBoss              |                   1 |
| Thường             |                   2 |

Giá trị càng nhỏ thì mức ưu tiên càng cao.

Ví dụ:

- Hỗ trợ đặc biệt có giá trị 0 nên đứng trước SkyBoss.
- SkyBoss có giá trị 1 nên đứng trước Thường.
- Thường có giá trị 2 nên đứng cuối.

### 3.3. Tách hàng và chữ ghế

Ví dụ ghế `31F`:

- Hàng ghế: 31.
- Chữ ghế: F.

Ví dụ ghế `25D`:

- Hàng ghế: 25.
- Chữ ghế: D.

### 3.4. Hàm so sánh hai khách

Có thể xây dựng khóa sắp xếp như sau:

```python
def passenger_key(passenger):
    priority = {
        "Hỗ trợ đặc biệt": 0,
        "SkyBoss": 1,
        "Thường": 2
    }

    row = int(passenger[2][:-1])
    seat_letter = passenger[2][-1]

    return (
        priority[passenger[1]],
        -row,
        seat_letter
    )
```

Ý nghĩa:

- `priority[passenger[1]]`: nhóm có ưu tiên cao đứng trước.
- `-row`: đổi dấu hàng ghế để hàng lớn hơn có giá trị nhỏ hơn.
- `seat_letter`: chữ ghế tăng dần.

Như vậy, chỉ cần so sánh hai tuple theo thứ tự từ trái sang phải là đáp ứng đủ ba tiêu chí.

**Ví dụ:**

```text
A = (0, -18, "B")
B = (1, -40, "A")
```

A đứng trước B vì A thuộc nhóm Hỗ trợ đặc biệt, có mức ưu tiên cao hơn SkyBoss.

Một ví dụ khác:

```text
A = (2, -31, "A")
B = (2, -31, "F")
```

A đứng trước B vì cùng nhóm và cùng hàng, nhưng chữ A đứng trước chữ F.

### 3.5. Hàm kiểm tra khách a có đứng trước khách b không

```text
comes_before(a, b):

    Lấy khóa của a
    Lấy khóa của b

    NẾU khóa a < khóa b:
        TRẢ VỀ True

    NGƯỢC LẠI:
        TRẢ VỀ False
```

Khi triển khai Insertion Sort:

- Nếu khóa khách trước nhỏ hơn hoặc bằng khóa khách đang xét: giữ nguyên.
- Nếu khóa khách trước lớn hơn: dịch khách trước sang phải.

Nhờ vậy, thuật toán xử lý được cả ba tiêu chí mà không cần viết ba vòng lặp riêng.

## 4. Insertion Sort: giải thuật, lưu đồ, chạy tay

### 4.1. Ý tưởng thuật toán

Insertion Sort là thuật toán sắp xếp bằng cách chia danh sách thành hai phần:

- Phần bên trái: đã được sắp xếp.
- Phần bên phải: chưa được sắp xếp.

Ở mỗi bước:

1. Lấy một phần tử từ phần chưa sắp xếp, gọi là `key`.
2. So sánh `key` với các phần tử bên trái.
3. Nếu phần tử bên trái đứng sau `key`, dịch phần tử đó sang phải một vị trí.
4. Tiếp tục cho đến khi tìm được vị trí phù hợp.
5. Chèn `key` vào vị trí trống.
6. Chuyển sang phần tử tiếp theo.

Sau mỗi bước, phần bên trái tiếp tục được sắp xếp.

### 4.2. Mã giả Insertion Sort

```text
insertion_sort(passengers):

    Tạo bản sao danh sách passengers

    n = số phần tử

    LẶP i từ 1 đến n - 1:

        key = passengers[i]
        j = i - 1

        TRONG KHI j >= 0 VÀ passengers[j] đứng sau key:

            passengers[j + 1] = passengers[j]
            j = j - 1

        passengers[j + 1] = key

    TRẢ VỀ danh sách đã sắp xếp
```

**Điểm quan trọng:**

- Bắt đầu từ vị trí thứ 2 (`i = 1`) vì phần tử đầu tiên được xem là đã sắp xếp.
- `key` là khách đang cần tìm vị trí.
- `j` dùng để duyệt ngược phần danh sách đã sắp xếp.
- Khi gặp khách có khóa nhỏ hơn hoặc bằng `key`, dừng dịch chuyển và chèn `key` vào sau khách đó.

### 4.3. Lưu đồ thuật toán

### 4.4. Dữ liệu 6 khách mẫu

Danh sách ban đầu theo thứ tự nhập:

| Mã vé | Nhóm    | Ghế |
| ------- | -------- | ---- |
| VJ1001  | Thường | 12C  |
| V       |          |      |
