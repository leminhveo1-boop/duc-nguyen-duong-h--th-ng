#!/usr/bin/env python3
"""
🎙️ Auto Transcribe — Đức Nguyên Đường (Content Factory Engine)
Tự động phiên âm ghi âm → Thư viện Second Brain

Cấu trúc:
- Vault: D:/DucNguyenDuong/second-brain
- Inbox: 00-Inbox
- Stories: 01-Atomic/Stories
- Data Points (Global): 01-Atomic/Data-Points
"""

import os
import sys
import re
import time
import argparse
import logging
import io
from pathlib import Path
from datetime import datetime

# Đảm bảo in ra tiếng Việt đúng định dạng terminal
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Cấu hình FFmpeg (Copy từ bản gốc)
os.environ["PATH"] += os.pathsep + r"C:\Users\DELL\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.1-full_build\bin"

# ──────────────────────────────────────────────
# CẤU HÌNH ĐƯỜNG DẪN DUC NGUYEN DUONG
# ──────────────────────────────────────────────

VAULT_DIR = Path(r"D:\DucNguyenDuong\second-brain")
INBOX_DIR = VAULT_DIR / "00-Inbox"
STORIES_DIR = VAULT_DIR / "01-Atomic" / "Stories"
DATA_POINTS_DIR = VAULT_DIR / "01-Atomic" / "Data-Points"
GUIDES_DIR = VAULT_DIR / "01-Atomic" / "Guides"

AUDIO_EXTENSIONS = {".m4a", ".mp3", ".wav", ".ogg", ".webm", ".aac", ".flac"}
WHISPER_MODEL = "large"  # Cấp Global - Chính xác nhất
WHISPER_LANGUAGE = "vi"
PROCESSED_MARKER = ".transcribed"

# ──────────────────────────────────────────────
# LOGGING
# ──────────────────────────────────────────────

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger("transcribe_engine")

# ──────────────────────────────────────────────
# WHISPER MODEL (lazy load)
# ──────────────────────────────────────────────

_model = None

def get_model():
    global _model
    if _model is None:
        import whisper
        import torch
        device = "cuda" if torch.cuda.is_available() else "cpu"
        log.info(f"🔄 Đang tải Whisper model '{WHISPER_MODEL}' trên {device.upper()}...")
        _model = whisper.load_model(WHISPER_MODEL, device=device)
        log.info(f"✅ Model đã sẵn sàng! ({device.upper()})")
    return _model

# ──────────────────────────────────────────────
# PHIÊN ÂM
# ──────────────────────────────────────────────

def transcribe_audio(audio_path: Path) -> dict:
    model = get_model()
    log.info(f"🎙️ Đang phiên âm: {audio_path.name}")
    start_time = time.time()
    result = model.transcribe(
        str(audio_path),
        language=WHISPER_LANGUAGE,
        task="transcribe",
        verbose=False,
    )
    elapsed = time.time() - start_time
    log.info(f"✅ Phiên âm xong! ({elapsed:.1f}s)")
    return result

# ──────────────────────────────────────────────
# TRÍCH XUẤT THÔNG TIN
# ──────────────────────────────────────────────

def extract_info_from_filename(filename: str) -> dict:
    info = {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "time": datetime.now().strftime("%H:%M"),
        "patient_name": "",
    }
    match = re.search(r"(\d{4})(\d{2})(\d{2})(\d{2})(\d{2})(\d{2})", filename)
    if match:
        y, m, d, hh, mm, ss = match.groups()
        info["date"] = f"{y}-{m}-{d}"
        info["time"] = f"{hh}:{mm}"
    return info

def find_linked_note(audio_path: Path) -> Path | None:
    audio_name = audio_path.name
    search_pattern = f"![[{audio_name}]]"
    for md_file in VAULT_DIR.rglob("*.md"):
        try:
            content = md_file.read_text(encoding="utf-8")
            if search_pattern in content:
                log.info(f"📎 Tìm thấy note liên kết: {md_file.name}")
                return md_file
        except:
            continue
    return None

# ──────────────────────────────────────────────
# LƯU TRỮ (GLOBAL & ATOMIC)
# ──────────────────────────────────────────────

def create_patient_record(audio_path: Path, transcription: str, info: dict, linked_note: Path | None) -> Path:
    patient_name = linked_note.stem if linked_note else f"Ghi-am-{info['date']}-{info['time'].replace(':', '')}"
    content = f"""---
type: patient-record
patient_name: "{patient_name}"
date: {info['date']}
time: "{info['time']}"
source_audio: "{audio_path.name}"
status: transcribed
created: {datetime.now().strftime("%Y-%m-%dT%H:%M:%S")}
---
# 🏥 Hồ Sơ: {patient_name}
> 📅 Ngày khám: {info['date']} | ⏰ {info['time']}
> 🎙️ Nguồn: `{audio_path.name}`

---
## 🎙️ Nội dung phiên âm
{transcription}
"""
    INBOX_DIR.mkdir(parents=True, exist_ok=True)
    output_path = INBOX_DIR / f"{patient_name}.md"
    if linked_note and linked_note.exists():
        existing_content = linked_note.read_text(encoding="utf-8")
        updated_content = existing_content.replace(f"![[{audio_path.name}]]", f"![[{audio_path.name}]]\n\n{content}")
        linked_note.write_text(updated_content, encoding="utf-8")
        output_path = linked_note
    else:
        output_path.write_text(content, encoding="utf-8")
    return output_path

def create_story_summary(audio_path: Path, transcription: str, info: dict, patient_name: str) -> Path:
    slug = re.sub(r"[^\w\s-]", "", patient_name.lower())
    slug = re.sub(r"[\s]+", "-", slug).strip("-")
    content = f"""---
type: story
subtype: patient-case
protagonist: "{patient_name}"
topic: ["patient", "consultation"]
status: raw
created: {info['date']}
source_file: "{audio_path.name}"
---
# Câu chuyện: {patient_name}
> ⚠️ **Nội dung phiên âm tự động**
## 🎙️ Nội dung phiên âm
{transcription}
"""
    STORIES_DIR.mkdir(parents=True, exist_ok=True)
    output_path = STORIES_DIR / f"story-{slug}-{info['date']}.md"
    output_path.write_text(content, encoding="utf-8")
    return output_path

def create_global_data_point(audio_path: Path, transcription: str, info: dict, patient_name: str) -> Path:
    slug = re.sub(r"[^\w\s-]", "", patient_name.lower())
    slug = re.sub(r"[\s]+", "-", slug).strip("-")
    content = f"""---
type: data-point
subtype: raw-transcript
source: "{audio_path.name}"
date: {info['date']}
time: "{info['time']}"
patient: "{patient_name}"
tags: ["#transcript", "#raw-data"]
---
# Raw Transcript: {patient_name} ({info['date']})
## 🎙️ Nội dung phiên âm
{transcription}

---
📎 *Lưu trữ Global - Đức Nguyên Đường Content Factory*
"""
    DATA_POINTS_DIR.mkdir(parents=True, exist_ok=True)
    output_path = DATA_POINTS_DIR / f"raw-{slug}-{info['date']}.md"
    output_path.write_text(content, encoding="utf-8")
    return output_path

# ──────────────────────────────────────────────
# XỬ LÝ CHÍNH
# ──────────────────────────────────────────────

def process_audio_file(audio_file):
    audio_path = Path(audio_file).resolve()
    if not audio_path.exists():
        log.error(f"❌ File không tồn tại: {audio_path}")
        return

    # 1. Phiên âm
    result = transcribe_audio(audio_path)
    transcription = result["text"].strip()
    if not transcription: return

    # 2. Thông tin
    info = extract_info_from_filename(audio_path.name)
    linked_note = find_linked_note(audio_path)
    patient_name = linked_note.stem if linked_note else f"Ghi-am-{info['date']}-{info['time'].replace(':', '')}"

    # 3. Lưu trữ 3 cấp
    rec_path = create_patient_record(audio_path, transcription, info, linked_note)
    story_path = create_story_summary(audio_path, transcription, info, patient_name)
    dp_path = create_global_data_point(audio_path, transcription, info, patient_name)

    log.info(f"✅ Hoàn thành: {audio_path.name}")
    log.info(f"   📋 Inbox: {rec_path.name}")
    log.info(f"   📊 Global: {dp_path.name}")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("file", nargs="?")
    parser.add_argument("--watch", action="store_true")
    args = parser.parse_args()

    if args.file:
        process_audio_file(args.file)
    else:
        print("💡 Vui lòng cung cấp file hoặc dùng --watch")

if __name__ == "__main__":
    main()
