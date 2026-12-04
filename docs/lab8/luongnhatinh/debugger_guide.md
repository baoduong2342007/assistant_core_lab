# Lab 08 Debugger Guide — `practice/grades_utils.py`

- **Author:** Lương Nhật Minh (`luongnhatinh`)
- **Purpose:** Hướng dẫn đặt breakpoint và chạy debugger (`pdb`, `pytest --pdb`, `breakpoint()`, VS Code) cho bài warm-up `practice/grades_utils.py` (`BUG-1`..`BUG-3`).

---

## 1. Lưu ý quan trọng khi debug với `pytest`

Khi chạy `pytest` kèm debugger tương tác (`pdb` hoặc `breakpoint()`), **bắt buộc thêm cờ `-s`** (`--capture=no`). Nếu thiếu `-s`, `pytest` bắt luồng stdin/stdout và sẽ báo lỗi:

```text
OSError: pytest: reading from stdin while output is captured! Consider using -s.
```

---

## 2. Cách 1 — Đặt breakpoint trực tiếp bằng `python -m pdb` (nhanh nhất trên terminal)

Chạy từ thư mục gốc repo:

```powershell
.\.venv\Scripts\python.exe -m pdb -m pytest -s -q practice/test_grades_utils.py -k "bug1 or bug2 or bug3"
```

Trong dấu nhắc `(Pdb)`, gõ lần lượt các lệnh sau để đặt breakpoint tại 3 hàm lỗi rồi chạy qua từng ca:

```text
b practice/grades_utils.py:13   # bên trong average()
b practice/grades_utils.py:19   # bên trong top_n()
b practice/grades_utils.py:25   # bên trong add_grade()
c                               # chạy tới breakpoint 1 (BUG-1)
p scores                        # in [] -> chuẩn bị chia len(scores) == 0
c                               # chạy tới breakpoint 2 (BUG-2)
p (n, ranked)                   # in (3, ['An', 'Chi', 'Dung', 'Binh']) -> ranked[: n - 1] cắt mất 'Dung'
c                               # chạy tới breakpoint 3 lần gọi 1 (BUG-3)
p (name, grade, book, id(book)) # id(book) của dict mặc định lần gọi 1
c                               # chạy tới breakpoint 3 lần gọi 2 (BUG-3)
p (name, grade, book, id(book)) # cùng id(book) -> hai lớp dùng chung 1 dict!
q                               # thoát pdb
```

### Kết quả quan sát thực tế trên bản có lỗi (`practice/grades_utils.py` gốc)

```text
(Pdb) Breakpoint 1 at ...\practice\grades_utils.py:13
(Pdb) Breakpoint 2 at ...\practice\grades_utils.py:19
(Pdb) Breakpoint 3 at ...\practice\grades_utils.py:25
> ...\practice\grades_utils.py(13)average()
-> return round(sum(scores) / len(scores), 2)
(Pdb) []
> ...\practice\grades_utils.py(19)top_n()
-> return ranked[: n - 1]
(Pdb) (3, ['An', 'Chi', 'Dung', 'Binh'])
> ...\practice\grades_utils.py(25)add_grade()
-> return book
(Pdb) ('An', 8.0, {'An': [8.0]}, 2405250354496)
> ...\practice\grades_utils.py(25)add_grade()
-> return book
(Pdb) ('Binh', 6.0, {'An': [8.0], 'Binh': [6.0]}, 2405250354496)
```

---

## 3. Cách 2 — Post-mortem tự dừng ngay tại dòng lỗi (`pytest --pdb`)

Không cần biết trước số dòng; `pytest` sẽ mở `(Pdb)` ngay tại frame phát sinh exception / assertion fail:

```powershell
.\.venv\Scripts\python.exe -m pytest -s -q practice/test_grades_utils.py -k "bug1 or bug2 or bug3" --pdb
```

Các lệnh hữu ích tại `(Pdb)`:
- `l` (`list`): xem ngữ cảnh code quanh dòng đang dừng.
- `w` (`where`): xem call stack; dùng `u` (`up`) / `d` (`down`) để lên xuống frame (ví dụ từ dòng `assert` ở test nhảy xuống hoặc lên).
- `p <expr>` / `pp <expr>`: in giá trị biến.
- `c` (`continue`): tiếp tục sang test lỗi kế tiếp; `q`: thoát.

---

## 4. Cách 3 — Dùng `breakpoint()` trong code (Python 3.7+)

1. Chèn `breakpoint()` tạm thời vào dòng cần kiểm tra trong `practice/grades_utils.py` (nhớ xóa trước khi commit!).
2. Chạy `.\.venv\Scripts\python.exe -m pytest -s -q practice/test_grades_utils.py`.
3. Khi cần chạy nhanh không dừng ở `breakpoint()`, đặt biến môi trường `$env:PYTHONBREAKPOINT="0"` (PowerShell) hoặc `PYTHONBREAKPOINT=0` (Linux/macOS/CI).

---

## 5. Cách 4 — Debug trong VS Code (GUI)

1. Mở `practice/grades_utils.py`, click vào lề trái các dòng thân hàm `average`, `top_n`, `add_grade` để đặt chấm đỏ (breakpoint).
2. Chọn interpreter `.venv\Scripts\python.exe` (Ctrl+Shift+P → `Python: Select Interpreter`).
3. Mở tab **Testing** (hoặc tạo `.vscode/launch.json` chạy module `pytest` với `args: ["-q", "practice/test_grades_utils.py"]`) rồi bấm **Debug Test**.
4. Kiểm tra bảng **Variables** và **Call Stack** bên trái để thấy `scores == []`, `ranked[: n - 1]`, và hai lần gọi `add_grade()` dùng chung `book`.
