# Lab 08 Warm-up Integration & CI Audit — Handoff for Dương (`baoduong2342007`)

- **Owner:** Lương Nhật Minh (`luongnhatinh`)
- **Reviewer:** Bảo (`simble2k`)
- **Base `main`:** `4a5958bd74b5d769ee98eb86383ce0f4ecff035e` (`4a5958b`)
- **Starter source:** `CSC10014-at-fit-hcmus/public_materials@397639e11ac3bb47516d5de8211ccbfb3955794a` (`lab08/practice/`)

---

## 1. Bộ warm-up đề xuất ghép vào bản tích hợp (`7 passed`)

Các tệp warm-up đã hoàn thiện, định dạng Ruff sạch và đạt `7/7`:
- [practice/grades_utils.py](../../../practice/grades_utils.py)
- [practice/test_grades_utils.py](../../../practice/test_grades_utils.py)
- [practice/bug_reports/BUG-1.md](../../../practice/bug_reports/BUG-1.md)
- [practice/bug_reports/BUG-2.md](../../../practice/bug_reports/BUG-2.md)
- [practice/bug_reports/BUG-3.md](../../../practice/bug_reports/BUG-3.md)

### Trình tự Red → Green đã xác minh

1. **Red (trước khi sửa `practice/grades_utils.py`):**
   - `.\.venv\Scripts\python.exe -m pytest -q practice/test_grades_utils.py`
   - Kết quả: **`3 failed, 4 passed in 0.40s`** (`ZeroDivisionError` ở `test_bug1_average_empty`, thiếu `'Dung'` ở `test_bug2_top_n_returns_n`, shared `{}` ở `test_bug3_add_grade_new_book_each_time`).
2. **Green (sau khi sửa `practice/grades_utils.py`):**
   - Từ root: `.\.venv\Scripts\python.exe -m pytest -q practice/test_grades_utils.py` → **`7 passed in 0.08s`**
   - Từ thư mục `practice/`: `Push-Location practice; ..\.venv\Scripts\python.exe -m pytest -q test_grades_utils.py; Pop-Location` → **`7 passed in 0.09s`**

---

## 2. Rà soát `.github/workflows/ci.yml` và ma trận hai phiên bản Python (`3.10` & `3.12`)

### Cập nhật CI trong [.github/workflows/ci.yml](../../../.github/workflows/ci.yml)
1. Bổ sung `redteam/` vào bước quét conflict markers:
   ```yaml
   ! git grep -E "<<<<<<<|=======|>>>>>>>" src/ tests/ ui/ practice/ redteam/ scripts/ sql/
   ```
2. Bổ sung kiểm tra warm-up Lab 08 trong bước **Run Pytest suite**:
   ```yaml
   python -m pytest -q practice/test_grades_utils.py
   ```
3. Bổ sung bước chạy red-team Lab 08 với `LLM_PROVIDER: stub`:
   ```yaml
   python redteam/run_redteam.py
   ```

### Kết quả kiểm tra đa phiên bản Python trên máy local

| Môi trường Python | Lệnh kiểm tra | Kết quả thực tế | Ghi chú tương thích `3.10` / `3.12` |
|---|---|---|---|
| `.venv` — **Python 3.11.9** (`pytest 8.3.3`, `ruff 0.6.9` theo `requirements.txt`) | `pytest` toàn bộ, `practice/test_grades_utils.py` (root & `practice/`), `redteam/run_redteam.py`, `eval/compare_paths.py`, `ruff check .`, `ruff format --check .`, `ruff check --select BLE .` | Tất cả đạt (`99 files already formatted`, `All checks passed!`, `12/12` red-team, `20/20` & `45/45` eval, `15/15` SQL) | Khớp `requirements.txt` (`pytest==8.3.3`, `ruff==0.6.9`) và cấu hình CI (`requires-python = ">=3.10"`, rule `UP`). |
| System — **Python 3.11.9** (`pytest 9.1.1`, `ruff 0.17.0`) | `ruff check .`, `ruff format --check .` | `ruff check .` → `All checks passed!`; `ruff format --check .` → mọi tệp Lab 08 đều đạt, chỉ báo 2 tệp có sẵn trên `main` (`tests/test_lab6_integration.py`, `ui/logic.py`) do khác phiên bản formatter `0.6.9` vs `0.17.0` | Giải thích vì sao CI dùng bản pin `ruff==0.6.9` trong `requirements.txt`. |
| MSYS2 — **Python 3.12.11** (`C:\msys64\ucrt64\bin\python.exe`) | Chạy `test_grades_utils` trực tiếp (7/7 assertions) + `compileall` kiểm tra cú pháp toàn bộ `src/`, `tests/`, `practice/`, `redteam/`, `ui/`, `eval/`, `scripts/` | `Python 3.12.11 7/7 OK`; `compileall` toàn repo thoát mã `0` | MSYS2 không cài `pip`/`pytest`/`ruff`, nên toàn bộ `pytest` trên Python `3.10` và `3.12` đầy đủ sẽ do GitHub Actions matrix `["3.10", "3.12"]` xác minh khi đẩy PR. |
