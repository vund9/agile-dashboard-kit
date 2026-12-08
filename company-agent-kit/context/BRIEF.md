# Bối cảnh công việc chung

Đây là workspace khởi đầu, chưa kết nối dữ liệu công ty. Không có lịch sử chat ở nhà trong gói.
- Mục tiêu hiện tại: kiểm tra một tác vụ giả lập đầu-cuối trước khi dùng nguồn thật.
- Chọn host theo môi trường người dùng muốn dùng. Với Gemini web đọc gemini-team/START-HERE-GEMINI-TEAM.md; với CLI kiểm launcher hiện có hoặc Copilot Agent theo quyền. CLI có thể là worker/host sau kiểm thử; không tự mặc định tương thích toàn bộ Claude Code.
- Nếu môi trường có launcher nội bộ (ví dụ claude-launcher), giữ nguyên cấu hình. Launcher có thể mở một runtime khác; cần kiểm runtime/version, tool calling, model ID và quota riêng. Đây là mẫu tổng quát, không xác nhận cấu hình của tổ chức nào.
- Các lựa chọn có thể dùng: Rovo, Gemini và GitHub Copilot, tùy tài khoản tổ chức. Mọi khả năng đều khởi đầu chưa xác minh.
- Giao tiếp: tóm tắt ngắn, dễ hiểu trước; chi tiết trong artifact. Người dùng đưa yêu cầu cụ thể thì tiếp tục yêu cầu đó.
- Nguồn được phép trong lần chạy đầu: fixtures/demo-status.csv và tasks/DEMO-001.md.
- Không có yêu cầu bật lại bot/lịch/dữ liệu dự án cũ hoặc kết nối máy ở nhà.

Khi bắt đầu dự án thật, owner bổ sung mục tiêu, nguồn đã được công ty cho phép, người nhận và ràng buộc tại đây. Giữ bản tóm tắt ngắn; quyết định dài lưu context/DECISIONS.md.
