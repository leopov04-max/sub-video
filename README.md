# sub-video

Kho này chứa bộ skill `video-subtitle` dùng cho Codex khi làm phụ đề video nhạc: tải nguồn, tách audio/frame, canh timing, thiết kế `.ass`, xuất `.srt` YouTube, render preview và dựng video chất lượng cao.

Skill được tổng hợp từ kinh nghiệm các project sub theo thứ tự tiến bộ dần, từ các bản đơn giản tới bản 3 ngôn ngữ phức tạp.

## Thông tin nhóm dịch

- Nhóm dịch: Observer Team
- Bản dịch tiếng Việt bởi: Askarefr

Xem thêm: [TRANSLATION_TEAM.md](TRANSLATION_TEAM.md)

## Cách tải bộ skill về máy mới

### 1. Cài các công cụ cần thiết

Trên Windows, nên có:

- Git
- Python 3.10+
- ffmpeg
- PowerShell
- Codex CLI / môi trường Codex có hỗ trợ skill

Cài nhanh bằng PowerShell nếu dùng `winget`:

```powershell
winget install Git.Git
winget install Python.Python.3.10
winget install Gyan.FFmpeg
```

Kiểm tra:

```powershell
git --version
python --version
ffmpeg -version
```

### 2. Clone repo

Clone bằng SSH:

```powershell
cd D:\edit_video
git clone git@github.com:leopov04-max/sub-video.git
```

Hoặc clone bằng HTTPS:

```powershell
cd D:\edit_video
git clone https://github.com/leopov04-max/sub-video.git
```

Sau khi clone, thư mục sẽ có dạng:

```text
sub-video/
├── README.md
├── TRANSLATION_TEAM.md
└── video-subtitle/
```

## Cách cài skill vào máy mới

Bạn có 2 cách dùng.

### Cách A: dùng trực tiếp từ thư mục repo

Khi làm việc với Codex, yêu cầu:

```text
Hãy dùng skill video-subtitle tại D:\edit_video\sub-video\video-subtitle để làm phụ đề video này.
```

Cách này tiện nếu bạn muốn sửa skill trong repo rồi commit/push lại.

### Cách B: copy vào thư mục skills của Codex

Copy folder `video-subtitle` vào thư mục skill cá nhân:

```powershell
$skillHome = "$env:USERPROFILE\.codex\skills"
New-Item -ItemType Directory -Force -Path $skillHome
Copy-Item -Recurse -Force "D:\edit_video\sub-video\video-subtitle" $skillHome
```

Sau đó mở phiên Codex mới. Skill sẽ xuất hiện với tên:

```text
video-subtitle
```

## Cách sử dụng nhanh

### Audit file ASS

```powershell
python video-subtitle\scripts\ass_audit.py samples\Butterfly_in_Ashes.3lang.ass
```

Script này kiểm tra:

- PlayRes
- Style
- Số dòng Dialogue/Comment
- Cue id `CN/EN/VI`
- Note marker `[1]`, `[2]` có bám câu và có giải thích không

### Xuất SRT cho YouTube

Ví dụ xuất tiếng Việt từ style `VietnameseBottom`:

```powershell
python video-subtitle\scripts\ass_to_srt.py samples\Butterfly_in_Ashes.3lang.ass --style VietnameseBottom --out Butterfly_in_Ashes.vi.srt
```

Ví dụ xuất tiếng Anh:

```powershell
python video-subtitle\scripts\ass_to_srt.py samples\Butterfly_in_Ashes.3lang.ass --style EnglishMid --out Butterfly_in_Ashes.en.srt
```

### Tải video YouTube

```powershell
python video-subtitle\scripts\download_youtube_media.py "https://youtu.be/VIDEO_ID" --mode video --quality 1440p --out-dir downloads
```

Tải audio MP3:

```powershell
python video-subtitle\scripts\download_youtube_media.py "https://youtu.be/VIDEO_ID" --mode mp3 --out-dir downloads
```

### Tách video thành frame và audio

```powershell
python video-subtitle\scripts\extract_media_assets.py input.mp4 --frames-fps 2 --audio-format wav --out-dir extracted
```

Tách riêng một đoạn:

```powershell
python video-subtitle\scripts\extract_media_assets.py input.mp4 --start 00:03:44 --to 00:04:19 --frames-fps 4 --audio-format wav --out-dir chant_check
```

### Render preview frame để kiểm tra layout

```powershell
powershell -ExecutionPolicy Bypass -File video-subtitle\scripts\render_preview_frames.ps1 `
  -Video input.mp4 `
  -Ass subtitles.ass `
  -Times "00:01:06,00:03:58" `
  -OutDir preview_frames
```

### Dựng video từ ảnh + audio + phụ đề

```powershell
powershell -ExecutionPolicy Bypass -File video-subtitle\scripts\make_youtube_video.ps1 `
  -Image cover.png `
  -Audio song.wav `
  -Ass subtitles.ass `
  -Out final_upload.mp4 `
  -Width 2560 `
  -Height 1440 `
  -Fps 30 `
  -CRF 16
```

## Cấu trúc repo

```text
video-subtitle/
├── SKILL.md
├── agents/openai.yaml
├── references/
│   ├── project-evolution.md
│   ├── ass-style-patterns.md
│   ├── timing-and-sync-workflow.md
│   ├── notes-credits-and-layout.md
│   ├── media-ingest-and-render.md
│   ├── lyric-subtitle-sources.md
│   └── export-render-checklist.md
├── assets/templates/
│   ├── bilingual-1080p.ass
│   └── trilingual-white-frame-1440p.ass
└── scripts/
    ├── ass_audit.py
    ├── ass_to_srt.py
    ├── download_youtube_media.py
    ├── extract_media_assets.py
    ├── make_youtube_video.ps1
    └── render_preview_frames.ps1
```

## File mẫu

Repo có file sub mẫu:

[samples/Butterfly_in_Ashes.3lang.ass](samples/Butterfly_in_Ashes.3lang.ass)

Đây là ví dụ layout 3 ngôn ngữ: Hán tự, tiếng Anh, tiếng Việt; có note bám câu và style tối ưu cho khung trắng trong video.
