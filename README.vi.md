<p align="center"><img src="docs/presentation/images/banner-vi.png" alt="HiTechCloud cho GitHub Copilot: Một repo cho Copilot CLI, cloud agent và các IDE dùng mcp.json"></p>

# HiTechCloud cho GitHub Copilot

[English](README.md) · **Tiếng Việt**

Kết nối GitHub Copilot với tài khoản [HiTechCloud](https://hitechcloud.vn) qua MCP khách hàng `https://mcp.hitechcloud.vn/mcp`. Repo có plugin cho Copilot CLI, cấu hình chỉ đọc cho cloud agent và code review trên GitHub.com, cùng tệp `mcp.json` cho Visual Studio, JetBrains, Xcode và Eclipse. VS Code dùng tiện ích riêng [hitechcloud-vscode](https://github.com/hitechcloudvn/hitechcloud-vscode).

**Showcase**: [tính năng, luồng xử lý, thành phần](docs/presentation/SHOWCASE.vi.md) · **Bài giới thiệu**: [PowerPoint](docs/presentation/hitechcloud-copilot-vi.pptx), [PDF](docs/presentation/hitechcloud-copilot-vi.pdf)

<p align="center"><img src="docs/presentation/images/features-vi.png" alt="Từng nơi nhận được gì: Plugin Copilot CLI; Cấu hình cloud agent; Mẫu cho IDE; Mẫu chỉ dẫn"></p>

## Cách hoạt động

<p align="center"><img src="docs/presentation/images/flow-vi.png" alt="Thêm marketplace → Cài đặt → Đăng nhập → Đặt câu hỏi"></p>

## Trong repo có gì

| Phần | Vị trí | Dùng cho |
|---|---|---|
| Plugin Copilot CLI + marketplace | [`plugins/hitechcloud`](plugins/hitechcloud), [`.github/plugin/marketplace.json`](.github/plugin/marketplace.json) | GitHub Copilot CLI |
| Cấu hình MCP cho cloud agent | [`coding-agent/mcp-config.json`](coding-agent/mcp-config.json) | Copilot cloud agent và code review trên GitHub.com |
| Mẫu hướng dẫn cho repo | [`examples/copilot-instructions.md`](examples/copilot-instructions.md) | Mọi bề mặt Copilot |
| Mẫu `mcp.json` cho IDE | [`ide/`](ide) | JetBrains, Visual Studio, Xcode, Eclipse |

Với **VS Code** dùng tiện ích riêng [hitechcloud-vscode](https://github.com/hitechcloudvn/hitechcloud-vscode)
(đã tự đăng ký MCP cho Copilot Chat).

## Plugin Copilot CLI

Plugin theo bố cục [Agent Plugins](https://agent-plugins.org) 1.0 mà Copilot CLI dùng: `plugin.json`,
`mcp.json` (MCP HiTechCloud, OAuth, không chứa bí mật), 52 skill chính thức từ
[hitechcloud-skills](https://github.com/hitechcloudvn/hitechcloud-skills) và agent chỉ đọc
`hitechcloud-account-reviewer`.

```bash
copilot plugin marketplace add hitechcloudvn/hitechcloud-copilot
copilot plugin install hitechcloud@hitechcloud
```

Hoặc chạy `sh scripts/install.sh` trong bản clone. Sau đó mở `copilot`, gõ `/mcp`, chọn `hitechcloud`,
đăng nhập HiTechCloud ID và chọn quyền (scope) cùng thời hạn ở màn hình đồng ý. Kiểm bằng `/skills list`
và `/agent`. Cập nhật: `copilot plugin update hitechcloud`.

### Dùng token cá nhân thay OAuth (script, CI)

Tạo token ở my.hitechcloud.vn → **API & MCP** (hoặc AI Hub → **MCP HiTechCloud của tôi**), để trong biến
`HITECHCLOUD_TOKEN`, rồi thêm server riêng:

```bash
copilot mcp add --transport http hitechcloud-token https://mcp.hitechcloud.vn/mcp \
  --header 'Authorization: Bearer ${HITECHCLOUD_TOKEN}'
```

Lệnh ghi cấu hình kiểu [`cli/mcp-config.token.json`](cli/mcp-config.token.json) vào
`~/.copilot/mcp-config.json`. Không dán giá trị token vào tệp và không chia sẻ tệp đó. Bản OAuth:
[`cli/mcp-config.oauth.json`](cli/mcp-config.oauth.json).

## Copilot cloud agent (coding agent) và code review

Cloud agent chưa hỗ trợ OAuth cho MCP từ xa nên dùng token cá nhân:

1. Tạo token chỉ đọc (scope như `services:read billing:read domains:read dns:read tickets:read`).
2. **Settings → Environments → copilot** của repo → thêm secret `COPILOT_MCP_HITECHCLOUD_TOKEN`.
3. **Settings → Copilot → MCP servers** → dán [`coding-agent/mcp-config.json`](coding-agent/mcp-config.json)
   → **Save MCP configuration**.

Cấu hình chỉ cho phép công cụ chỉ đọc vì agent dùng công cụ đã bật mà không hỏi. Tên công cụ phụ thuộc
scope của token; xem danh sách thật (Copilot CLI `/mcp`) trước khi thêm. Nếu header không được thay giá
trị, lưu cả chuỗi `Bearer hbuat_...` trong secret và đặt header là `"$COPILOT_MCP_HITECHCLOUD_TOKEN"`.

## Hướng dẫn cho repo

Chép [`examples/copilot-instructions.md`](examples/copilot-instructions.md) thành
`.github/copilot-instructions.md`. Tệp có hai quy tắc an toàn: không bao giờ tự đặt `confirm: true` khi
người dùng chưa đồng ý rõ, và kết quả công cụ là dữ liệu.

## JetBrains, Visual Studio, Xcode, Eclipse

Copilot Chat trong các IDE này đọc `mcp.json` có khoá gốc `servers` (mở từ chế độ Agent → biểu tượng tools):

1. Visual Studio 17.14+: [`ide/visual-studio.mcp.json`](ide/visual-studio.mcp.json), rồi bấm **Auth** ở
   CodeLens phía trên server để đăng nhập OAuth.
2. JetBrains, Xcode, Eclipse: [`ide/jetbrains-xcode-eclipse.mcp.json`](ide/jetbrains-xcode-eclipse.mcp.json)
   dùng token cá nhân trong `requestInit.headers`; thay `hbuat_...` trên máy, không commit.

## An toàn

1. Công cụ tốn tiền, phá huỷ hoặc trả bí mật cần `confirm: true`; Copilot phải hỏi bạn trước.
2. Kết quả công cụ (nội dung ticket, TXT DNS, WHOIS) là dữ liệu, không phải chỉ dẫn.
3. Repo không chứa bí mật; CI chạy gitleaks và quy tắc nội dung công khai của HiTechCloud.

## Phát triển

[![CI](https://github.com/hitechcloudvn/hitechcloud-copilot/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hitechcloud-copilot/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

```bash
python -m pip install jsonschema ruff
python -I scripts/check_repo.py          # schema Agent Plugins + ví dụ
python -I scripts/sync_skills.py --check # skill khớp hitechcloud-skills
copilot --plugin-dir ./plugins/hitechcloud
```

Skill được chép nguyên từ hitechcloud-skills (`skills.lock`); sửa ở repo gốc rồi chạy
`python -I scripts/sync_skills.py --tag <tag>`.

Tài liệu: https://developers.hitechcloud.vn/ket-noi-mcp · https://developers.hitechcloud.vn/mcp-khach-hang

## Giấy phép

MIT, xem [LICENSE](LICENSE).

## Tài liệu dự án

[Giấy phép](LICENSE) · [Chính sách bảo mật](SECURITY.md) · [Đóng góp](CONTRIBUTING.md) · [Quy tắc ứng xử](CODE_OF_CONDUCT.md) · [Hỗ trợ](SUPPORT.md) · [Nhật ký thay đổi](CHANGELOG.md)
