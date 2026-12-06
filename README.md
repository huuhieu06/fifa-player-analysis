<<<<<<< HEAD
## FIFA Players Projects
❗File .csv là datasheet ảo không phải dữ liệu thực tế 
=======
# FIFA Players Analysis

Sử dụng `pandas` và `matplotlib` để phân tích dữ liệu cầu thủ FIFA.

## Chức năng

- Hiển thị thống kê mô tả của dữ liệu cầu thủ.
- Tìm và xuất 10 cầu thủ có chỉ số `Overall` cao nhất.
- Lọc danh sách cầu thủ có quốc tịch Việt Nam.
- Vẽ biểu đồ 10 quốc gia có nhiều cầu thủ nhất.

## Cấu trúc thư mục

```text
fifa-player-analysis/
├── data/
│   ├── fifa_players_1000.csv
│   └── top10.csv
├── images/
│   └── fifa_players.png
├── src/
│   └── main.py
├── requirements.txt
└── README.md
```

## Cài đặt

Yêu cầu Python 3.11 trở lên.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Chạy chương trình
Từ thư mục gốc của dự án:

```powershell
python src/main.py
```

Chương trình sẽ:

- In thống kê và danh sách cầu thủ Việt Nam ra terminal.
- Ghi danh sách đầy đủ của 10 cầu thủ xuất sắc nhất vào `data/top10.csv`.
- Hiển thị và lưu biểu đồ số lượng cầu thủ theo quốc gia tại `images/fifa_players.png`.

## Dữ liệu

Tập dữ liệu chính là `data/fifa_players_1000.csv`, gồm các cột:

- `ID`, `Name`, `Age`, `Nationality`, `Club`
- `Position`, `Overall`, `Potential`
- `Value_Million_EUR`, `Wage_Thousand_EUR`

Kết quả bảng xếp hạng được lưu tại `data/top10.csv`.
>>>>>>> 656df04 (update folder)
