# KEE Agent · Ken Evidence Engineering
> **Làm đúng trước. Làm gọn sau. Chứng minh bằng kết quả.** 🚀

[English version](README.en.md) · [Hướng dẫn cài đặt](docs/INSTALL.md) · [16 nguyên tắc](skills/ken-evidence-engineering/references/PRINCIPLES.md) · [Báo cáo benchmark](docs/BENCHMARK.md)

![KEE Agent — Evidence first](assets/hero.svg)

## AI làm việc có bằng chứng
KEE Agent là một Agent Skill do **Ken phát triển**, không phải một model AI mới hay phần mềm điều khiển máy. Nó giúp AI biến mục tiêu thành tiêu chí, chọn thay đổi nhỏ đúng trọng tâm, kiểm tra đối nghịch, giới hạn vòng sửa và bàn giao bằng test/log/diff. Hướng nghiên cứu tham khảo các phương pháp kỹ thuật agent hiện đại; bộ 16 nguyên tắc là cách tổ chức độc lập của Ken.

### KEE giúp gì?
- **Lập trình:** hiểu yêu cầu, kiểm schema/bất biến, tránh code thừa, lặp thao tác và lỗi tương thích.
- **Công việc:** hợp đồng đầu ra, phân việc độc lập, ghi rõ tiến độ, phát hiện blocker, bàn giao kiểm được.
- **Hiệu năng:** giảm ngữ cảnh mặc định bằng bản lõi ngắn, chỉ đọc kiến thức liên quan, so sánh token/thời gian có kiểm soát.
- **An toàn:** quyền và STOP do chủ môi trường quyết định; bảo vệ dữ liệu, không tự cài, không gửi mạng, không phát hành nếu chưa được duyệt.
- **Học từ lỗi:** lưu bài học có chứng cứ và phạm vi, không huấn luyện lại trọng số AI, không tự đồng bộ bộ nhớ máy khác.
- **Chất lượng:** phân biệt unit test, tích hợp, runtime thật; không suy từ một phép thử thành bảo đảm không lỗi.

![Workflow](assets/workflow.svg)

## Kết quả đã đo
![Benchmark](assets/benchmark.svg)

| Codex, một lượt đối chứng | Quy tắc cũ | KEE mới |
|---|---:|---:|
| Kiểm thử độc lập | 35/35 | 35/35 |
| Tổng token (input + output, có cache) | 217.931 | 110.408 |
| Thời gian sinh và thực thi | 47,094 s | 39,031 s |
| Token đầu vào / đã cache | 216.160 / 174.640 | 108.931 / 94.215 |
| Token đầu ra | 1.771 | 1.477 |
| Dòng code kết quả | 86 | 90 |

**Giảm 49,34% tổng token và 17,12% thời gian trong lượt này**, độ đúng ngang nhau. Không tuyên bố giảm phí 49,34% vì token cache có cách tính khác. Bản cũ ít hơn 4 dòng code. Thử nghiệm Claude với bộ nguyên tắc Lauren Tan: hai bên 24/24; thử nghiệm Dot với bộ cũ: hai bên 35/35. [Chi tiết, giới hạn và cách chạy lại](docs/BENCHMARK.md).

### Video minh họa
![Video preview](assets/preview.jpg)

[▶ Xem/tải video đối chứng Codex thực tế (MP4)](assets/ken-comparison.mp4). Bản này chứa cảnh test thật đã làm mờ thông tin, lời Việt, phụ đề và số liệu; khẩu hình người dẫn chỉ căn theo cụm thoại, không dùng làm chứng cứ hiệu năng.

## Cài đặt nhanh
Tải ZIP từ GitHub hoặc clone repo. Sao chép nguyên thư mục `skills/ken-evidence-engineering` vào thư mục skill của AI:
- Codex: `.agents/skills/ken-evidence-engineering`
- Claude Code: `.claude/skills/ken-evidence-engineering`
- Cursor / Agent Skills khác: kiểm đường dẫn phiên bản trong [hướng dẫn](docs/INSTALL.md).
- AI chat: dán nội dung [PROMPT.md](skills/ken-evidence-engineering/references/PROMPT.md) hoặc bản EN. Không cần cài plugin hay cấp quyền PC.

Gọi: “Dùng skill ken-evidence-engineering để sửa lỗi này. Chốt tiêu chí, chạy test và báo kết quả có bằng chứng.”

**Tương thích cấu trúc Agent Skills; chưa kiểm runtime trên mọi nền tảng.** Hãy dùng trên bản sao dự án trước. Không ghi đè quy tắc sẵn có. Xem [hướng dẫn đầy đủ](docs/INSTALL.md).

## Kiểm gói
`python -B scripts/validate.py` — kiểm cấu trúc, 16 nguyên tắc, dữ liệu benchmark và asset. Gói không chạy lệnh hệ thống hay gọi mạng tự động.

## Phiên bản
v0.1.0 — bản phát hành phương pháp, không phải bản Ken Pro. Không liên kết/chứng nhận bởi nhà cung cấp AI nào. Nguồn tham khảo và credit ở [docs/SOURCES.md](docs/SOURCES.md).
