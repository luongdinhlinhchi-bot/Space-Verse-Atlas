# Danh sách kiểm tra độ phủ (vét cạn)

Mỗi lĩnh vực, mỗi nước có một tệp `coverage/<lĩnh vực>/<ISO>.md`.
Quy trình lặp cho mỗi nước:

1. Liệt kê **mọi thành phố** có cơ quan làm lĩnh vực đó (viện, trường, cơ quan vũ trụ).
2. Với mỗi thành phố, liệt kê **mọi cơ quan**.
3. Với mỗi cơ quan, tìm **trang danh sách nhân sự chính thức** và lấy **mọi người** đang làm việc.
4. Ghi trạng thái từng mục: ✅ đã có đủ người · 🟡 mới có lãnh đạo / một phần · ⛔ không có trang nhân sự công khai · ⬜ chưa làm.
5. Lặp lại vòng tìm kiếm (từ khoá khác, ngôn ngữ địa phương) cho tới khi không còn cơ quan mới.
