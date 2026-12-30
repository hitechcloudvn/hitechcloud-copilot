<p align="center"><img src="images/banner-vi.png" alt="HiTechCloud cho GitHub Copilot"></p>

# Showcase: HiTechCloud cho GitHub Copilot

[English](SHOWCASE.md) · **Tiếng Việt** · [Về README](../../README.vi.md)

Một repo cho Copilot CLI, cloud agent và các IDE dùng mcp.json.

Tải về: [PowerPoint](hitechcloud-copilot-vi.pptx) · [PDF](hitechcloud-copilot-vi.pdf)

## Copilot là nhiều sản phẩm khác nhau

| Trước đây | Với dự án này |
| --- | --- |
| Mỗi nơi dùng Copilot đòi một kiểu cấu hình | Mỗi nơi một tệp mẫu, để cạnh nhau trong repo |
| Cloud agent chạy công cụ đã bật mà không hỏi | Cấu hình của nó chỉ có công cụ đọc |
| Token bị dán vào tệp JSON | CLI dùng OAuth, cloud agent dùng secret của repo |

## Từng nơi nhận được gì

<img src="images/features-vi.png" alt="Plugin Copilot CLI; Cấu hình cloud agent; Mẫu cho IDE; Mẫu chỉ dẫn">

## Dùng từ Copilot CLI

<img src="images/flow-vi.png" alt="Thêm marketplace → Cài đặt → Đăng nhập → Đặt câu hỏi">

## Trong repo có gì

| Thành phần | Nhiệm vụ |
| --- | --- |
| plugins/hitechcloud | Plugin Copilot CLI |
| coding-agent/mcp-config.json | Cấu hình để dán vào phần cài đặt của repo |
| ide/ | mcp.json cho Visual Studio, JetBrains, Xcode và Eclipse |
| cli/ | Cấu hình CLI bản OAuth và bản token |
| examples/copilot-instructions.md | Chỉ dẫn dùng cho mọi nơi có Copilot |

## Bắt đầu với CLI

1. Thêm marketplace và cài plugin
2. Chạy /mcp và đăng nhập HiTechCloud ID
3. Hỏi tóm tắt dịch vụ và hoá đơn
4. Cấu hình cloud agent sau, dùng token chỉ đọc

```bash
copilot plugin marketplace add hitechcloudvn/hitechcloud-copilot
copilot plugin install hitechcloud@hitechcloud

copilot
#   /mcp          sign in to hitechcloud
#   /skills list
#   /agent

copilot plugin update hitechcloud
```

## Điều cần biết

- **Cloud agent không có OAuth.** Cần token cá nhân lưu làm secret trong environment của repo
- **Tên công cụ theo quyền.** Xem danh sách thật bằng /mcp trước khi thêm công cụ vào danh sách cho phép
- **Không commit token.** Mẫu cho JetBrains, Xcode, Eclipse có chỗ trống để bạn thay trên máy

## Xem trước bài giới thiệu

[<img src="images/deck-vi.png" alt="Xem trước bài giới thiệu">](hitechcloud-copilot-vi.pdf)
