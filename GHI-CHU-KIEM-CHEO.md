# Ghi chú kiểm chéo — One Line for 2027: Bitcoin and AI

Kèo: `u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0`
($2, 1 giải, 0 phí; đóng 22:45 VN 12/12/2026, blind 1 06:48 VN 11/12)
Repo: `nau-cheezy/one-line-2027-bitcoin-ai-20261210`

## Câu dự thi (bản chuẩn Codex, 10/12/2026 — dùng nguyên văn)

> A public AI agent benchmark launched in 2027 will probably require agents to pay a real Bitcoin Lightning invoice to pass at least one task.

- Số ký tự: **140** (1 dòng, tiếng Anh, thuần ASCII, có newline cuối)
- sha256 `entry.txt`:
  `abe9131b04c7255db611d03bc65042c2843e298b404a3364e211c9537da7fc80`
- Nguồn câu: `codex-ban-chuan/2026-12-10/one-line-2027-bitcoin-ai-codex.txt`
  (Codex tự chấm 10, 10, 10, 9, 9 theo thứ tự tiêu chí; Nâu đếm lại
  độc lập khớp 140 ký tự). Dự phòng 1: 122 ký tự (spending cap per
  task); dự phòng 2: 133 ký tự (web search dưới 100 sats).

## Kiểm đã chạy + kết quả

1. `MAKEFUN_OUTPUT_DIR=/tmp/one-line-2027-test python3 main.py` → exit 0,
   ghi `/tmp/one-line-2027-test/entry.txt` (140 ký tự), mode 0644.
2. Chạy lại lần 2 cùng thư mục → exit 0, đầu ra giống hệt lần 1
   từng byte (`cmp` khớp).
3. Mở file entry.txt ra đọc: đúng câu chốt từng byte, 140 ký tự
   (≤ 200 theo gate kèo), 1 dòng, thuần ASCII, sha256
   `abe9131b…` như trên.
4. Grep 2 danh sách cấm (`~/.ssh/makefun-chuoi-cam.txt`,
   `~/.ssh/makefun-redact.txt`) trên toàn bộ repo (trừ `.git`):
   0 kết quả — sạch.

## main.py

Câu chốt nhúng trực tiếp trong mã, kiểm 1 dòng, 1–200 ký tự, không
chỉ khoảng trắng, không ký tự điều khiển, thuần ASCII, UTF-8; ghi ra
`$MAKEFUN_OUTPUT_DIR/entry.txt` (mặc định `/output`), mode 0644,
xác minh lại nội dung đã ghi. Lỗi thì exit 1, không ghi file. Không
đọc file, không nhận argv, không gọi mạng. Python 3.13, chỉ dùng thư
viện chuẩn, offline.

## Lưu ý cho lượt bundle/nộp sau

- Repo này chưa chạy `makefun init` (không có `.makefun/`): lượt
  bundle cần init kit rồi mới đóng gói bản ghi phiên.
- Trang kèo make.fun trả 404 khi đọc bằng text fetch ngày 10/12
  (có thể cần đăng nhập/JS); thông tin kèo lấy theo brief giao việc
  + file bản chuẩn Codex.
