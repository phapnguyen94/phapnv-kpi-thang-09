# Nạp dữ liệu ngày mới cho KPI SS (link ?v=8)
Chạy trong /tmp/w (copy các file .py vào đó), cần S79.pkl = pickle các sheet của file Tracking KPI mới nhất (k9) và file trước (k7).
Thứ tự: l1/l2/inject (KPI sheet) → inj2 (fund+fx) → cev_build/cev_apply (combo) → mtn_write (Mục tiêu ngày) → rv_write (Báo cáo ngày) → lt_write (Lịch Tết) → aso_apply (ASO drill) → game_* (quay game) → dp_* (trưng bày).
Các script đã đối chiếu với số cũ trước khi ghi (mtn, rv, lt, aso khớp 99–100%). Ngày xử lý đang cố định trong script ('17' làm mốc cũ, '18' là ngày mới) — đổi khi nạp ngày khác.
Phần cần file riêng: Báo cáo viếng thăm (file lịch sử viếng thăm), Tồn kho NPP (file tồn kho mới).
