# DotDOS

For English users [README](./README.md)

Bản dịch này có dùng một ít Google Dịch vì trình độ Tiếng Anh thấp :(

**Một mô phỏng hệ điều hành nhỏ được viết bằng Python.**

DotDOS là một dự án mô phỏng hệ điều hành mang tính thử nghiệm, được phát triển bằng ngôn ngữ Python. Dự án này bao gồm một giao diện dòng lệnh (DotCMD) và một hệ thống tệp ảo tùy chỉnh (DotFS) dựa trên định dạng JSON.

Dự án bắt đầu như một thử nghiệm ngẫu hứng trong tuần thi cử vào ngày 9 tháng 12 năm 2026 

## Các tính năng

- [x] Giao diện dòng lệnh cơ bản (DotCMD)
- [x] Đĩa ảo dùng JSON
- [x] Đọc đĩa và viết đĩa
- [x] Tạo file
- [x] Tạo thư mục
- [x] Liệt kê các thư mục và file
- [x] Xóa thư mục và file
- [ ] Chỉnh sửa file
- [ ] Đổi tên file và thư mục
- [ ] Điều hướng thư mục
- [ ] Quản lí nhiều đĩa

*Những tính năng đã được đánh dấu thể hiện sự triển khai hiện tại và có thể vẫn còn những hạn chế.*

## Yêu cầu

- Bản Python 3.6 hoặc bản mới hơn

## Bắt đầu

Sao chép kho lưu trữ:

```bash
git clone https://github.com/Cool-Casio-guy/DotDOS.git
cd DotDOS
```

Chạy DotDOS:

```bash
python main.py
```

## Các lệnh khả dụng

| Lệnh | Mô tả |
|---|---|
| `HELP` | Hiển thị các lệnh khả dụng |
| `LIST` | Liệt kê các tệp và thư mục |
| `LIST -d` | Liệt kê các thư mục |
| `LIST -f` | Liệt kê các tệp |
| `NEWDIR <name>` | Tạo một thư mục |
| `CREATE <name>` | Tạo một tệp văn bản |
| `VER` | Hiển thị thông tin phiên bản |

## Phiên bản hiện tại

**v0.0.1**

Dự án này mang tính thử nghiệm và đang trong quá trình phát triển tích cực. Các tính năng, API và định dạng tệp có thể thay đổi.

## Giấy phép

Dự án này được cấp phép theo Giấy phép MIT. Xem [LICENSE_vi](LICENSE_vi) để biết thêm chi tiết.

---

Được tạo bởi **Khôi Béo** với một ít hỗ trợ từ ChatGPT và Github Copilot Inline Suggestion.