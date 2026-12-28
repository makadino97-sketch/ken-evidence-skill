# Ken Evidence Engineering (KEE)

**Tác giả:** Xuân Văn  
**Biệt danh:** Ken · [Hồ sơ tác giả](AUTHORS.md)

[English](README.en.md) · [Cài đặt](docs/INSTALL.md) · [16 nguyên tắc](skills/ken-evidence-engineering/references/PRINCIPLES.md) · [Kết quả kiểm thử](docs/BENCHMARK.md)

Tôi xây dựng KEE để AI làm việc có mục tiêu rõ ràng, không vòng lặp sửa lỗi vô tận, không thêm mã thừa và không báo hoàn thành khi chưa có bằng chứng. Bộ quy tắc gồm 16 nguyên tắc, dùng cho lập trình, nghiên cứu, kiểm thử, tự động hóa và phối hợp nhiều AI.

KEE không phải một mô hình AI mới. Nó là cách hướng dẫn AI làm việc. Bạn có thể cài như Agent Skill hoặc dùng làm quy tắc Markdown thường trực của dự án.

![Không gian lập trình minh họa](assets/workspace.jpg)

*Ảnh minh họa tạo cho tài liệu; số liệu thực nghiệm ở bên dưới.*

## Kết quả từ bài kiểm thử thật

Trong một lượt đối chứng trên Codex, hai bản dùng cùng model, cùng bài toán và cùng 35 ca kiểm. Đây là ảnh terminal thật, chỉ che các dòng chứa mã nhận dạng; không tạo ảnh số liệu giả.

![Màn hình kết quả Codex thực tế](assets/demo.gif)

[Xem hoặc tải video màn hình chạy thật – 20 giây](https://raw.githubusercontent.com/makadino97-sketch/ken-evidence-skill/main/assets/ken-comparison.mp4). Đoạn đầu ghi công việc đang chạy; đoạn cuối giữ khung kết quả thật. Không có nhân vật AI hay lời quảng cáo.

| Chỉ số | Bộ cũ | KEE |
|---|---:|---:|
| Ca kiểm độc lập | 35/35 | 35/35 |
| Token đầu vào | 216.160 | 108.931 |
| Token đầu vào từ cache | 174.640 | 94.215 |
| Token đầu ra | 1.771 | 1.477 |
| Tổng token | 217.931 | 110.408 |
| Thời gian | 47,094 giây | 39,031 giây |
| Dòng mã | 86 | 90 |

Lượt này KEE giảm **49,34% tổng token** và **17,12% thời gian**, nhưng không thắng về số dòng mã. Thử nghiệm riêng trên Claude với bản tóm lược phương pháp Lauren Tan: cùng 24/24; thử trên Dot với quy tắc cũ: cùng 35/35. Không suy ra mọi dự án nhanh hơn hoặc không có lỗi. [Xem phương pháp đo và giới hạn](docs/BENCHMARK.md).

## Quy trình làm việc

![Sơ đồ quy trình KEE](assets/workflow.svg)

![Rà soát code và đối chiếu thay đổi](assets/review.jpg)

*Ảnh minh họa cho việc rà soát thay đổi, không phải ảnh kiểm thử.*

## Bộ quy tắc làm được gì?

| Nhóm | Mục tiêu thực tế |
|---|---|
| Mục tiêu và tư duy | Chốt yêu cầu, kiểm giả định và phản chứng, tìm nguyên nhân gốc |
| Lập trình | Diff nhỏ, xử lý trạng thái, chống tác dụng kép, bảo toàn tương thích |
| Kiểm thử | Ca biên, kiểm đối nghịch, bằng chứng độc lập, hồi quy |
| Quản lý | Phân việc độc lập, retry hữu hạn, checkpoint và rollback |
| Hiệu năng | Đo token, thời gian, chất lượng và độ phức tạp cùng điều kiện |
| An toàn | Giữ quyền hạn, STOP, dữ liệu và phạm vi của chủ dự án |

Đọc [16 nguyên tắc chi tiết song ngữ](skills/ken-evidence-engineering/references/PRINCIPLES.md) để xem từng quy tắc, ý nghĩa và ví dụ cụ thể.

## Bắt đầu

![Sơ đồ cài đặt và kiểm tra kích hoạt KEE](assets/install-flow.svg)

**Cách 1 — dùng lâu dài làm quy tắc dự án.** Tải repository. Chạy lệnh xem trước, chỉ cài khi bạn đồng ý:

```sh
python scripts/install_rules.py --project "/path/to/your/project" --kind codex --lang vi
python scripts/install_rules.py --project "/path/to/your/project" --kind codex --lang vi --apply
```

Đổi `--kind` thành `claude`, `gemini`, `cursor` hoặc `generic`; lệnh chỉ thêm khối KEE vào file tương ứng, sao lưu trước, không xóa quy tắc cũ. Với AI không hỗ trợ tệp hướng dẫn mặc định, dán [prompt ngắn](skills/ken-evidence-engineering/references/PROMPT.md) vào phần chỉ dẫn hoặc chat.

**Cách 2 — Agent Skill.** Sao chép thư mục `skills/ken-evidence-engineering` vào thư mục Skill được nền tảng hỗ trợ. Khi bắt đầu việc, yêu cầu AI dùng KEE.

Cả hai cách đều yêu cầu kiểm tra AI đã đọc đúng nội dung ở đầu nhiệm vụ. Không giả định mọi AI tự nhận hoặc luôn tuân theo file. Hướng dẫn chi tiết cho Windows/macOS/Linux, AI có Skill, AI dùng Markdown và AI chat: [docs/INSTALL.md](docs/INSTALL.md).

## Kiểm thử và phạm vi

```sh
python -B scripts/validate.py
python -B scripts/test_install_rules.py
```

Skill không có dependency ngoài Python cho các công cụ tùy chọn; không tự gửi mạng, tự cài phần mềm hay cấp quyền PC. Quy tắc an toàn và phê duyệt hiện hành vẫn luôn áp dụng. Chưa nghiệm thu cài đặt trên mọi AI. Phiên bản tài liệu và cài đặt: **0.1.1**.

Nguồn nghiên cứu và ghi công: [docs/SOURCES.md](docs/SOURCES.md). Không phải sản phẩm hoặc phương pháp chính thức của bất kỳ bên thứ ba nào.
