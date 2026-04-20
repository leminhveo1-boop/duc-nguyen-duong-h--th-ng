# Content Factory — Universal Pipeline Engine v19.1
# Purpose: 7-phase pipeline phổ quát, đọc Voice DNA từ Persona Pack
# Updated: Cấu trúc mới — Second Brain PHẢI được quét TRƯỚC mọi phase

---

## Overview

Pipeline này là **engine trung tâm** của Content Factory. Nó KHÔNG chứa thông tin cá nhân (voice, persona, audience). Tất cả được đọc từ **Persona Pack** tại `02-content-factory/personas/[user]/`.

> ⚠️ **QUY TẮC BẮT BUỘC — SECOND BRAIN FIRST:**
> Trước khi chạy BẤT KỲ phase nào, hệ thống PHẢI quét `01-second-brain/` trước để tìm dữ liệu liên quan.
> Nếu Second Brain có dữ liệu → ƯU TIÊN dùng trước.
> Nếu Second Brain không có → mới tìm từ nguồn bên ngoài.

---

## Cấu Trúc Đường Dẫn (Path Map)

```yaml
# SECOND BRAIN (quét TRƯỚC)
second_brain:       01-second-brain/
obsidian_bridge:    01-second-brain/obsidian-bridge/
vault_template:     01-second-brain/vault-template/
vault_sample:       01-second-brain/vault-sample/

# CONTENT FACTORY (engine xử lý)
personas:           02-content-factory/personas/[user]/
engine:             02-content-factory/engine/
standards:          02-content-factory/standards/
workflows:          02-content-factory/workflows/
samples:            02-content-factory/samples/

# TÀI SẢN
assets:             03-tai-san/
```

---

## 🧠 Phase 0: Second Brain Scan (BẮT BUỘC — Chạy TRƯỚC Pipeline)

> **Đây là bước mới, chạy TRƯỚC tất cả 7 phases.**

- **Mục đích**: Quét `01-second-brain/` tìm mọi dữ liệu liên quan đến topic
- **Process**:
  1. Đọc `01-second-brain/obsidian-bridge/config.yaml` → lấy vault path + scan rules
  2. Đọc `01-second-brain/obsidian-bridge/injection-rules.md` → lấy DIKW injection rules
  3. Scan vault theo 4 tầng ưu tiên:
     - Tier 1: `01-Atomic/Stories/` (Wisdom — ưu tiên cao nhất)
     - Tier 2: `01-Atomic/Insights/` + `Frameworks/` (Knowledge)
     - Tier 3: `01-Atomic/Concepts/` + `Pain-Points/` (Information)
     - Tier 4: `01-Atomic/Quotes/` + `Data-Points/` (Data)
  4. Tạo **Second Brain Brief** chứa tất cả atoms liên quan
- **Output**: `second_brain_brief` (danh sách atoms + relevance scores)
- **POKA-YOKE Gate**: Phải ghi log kết quả scan (kể cả không tìm thấy gì)

---

## 7-Phase Pipeline

```
PHASE 0 → PHASE 1 → PHASE 2 → PHASE 3 → PHASE 4 → PHASE 5 → PHASE 6 → PHASE 7
 SCAN      IDEA     RESEARCH    HOOK    STRUCTURE  WRITING     QA      FORMAT
(brain)
```

### Phase 1: Idea Curation
- **Agent**: idea-curator-agent
- **Input**: Topic thô từ user + `second_brain_brief`
- **Process**: 
  1. Đọc `02-content-factory/personas/[user]/content-pillars.yaml` → xác định pillar phù hợp
  2. **Kiểm tra Second Brain Brief** → có stories/insights nào gợi ý góc nhìn không?
  3. Xác định core tension, hidden belief, contrarian angle
  4. Check diversity: không trùng pillar 3 bài liên tiếp
- **Output**: Idea brief (topic, pillar, angle, promise, brain_atoms_found)
- **POKA-YOKE Gate**: Phải có contrarian angle + viral score >= 7/10

### Phase 2: Research & Insight
- **Agent**: insight-agent
- **Input**: Idea brief + `second_brain_brief`
- **Process**:
  1. **ƯU TIÊN dữ liệu từ Second Brain Brief** (stories, insights, data-points)
  2. Đọc `02-content-factory/personas/[user]/authority-library.md` → tìm experts phù hợp
  3. **[DIKW Bridge]** Xử lý atoms từ `01-second-brain/obsidian-bridge/` theo injection-rules
  4. Bổ sung thêm: 2+ nghiên cứu, 1+ expert, 5+ con số cụ thể (nếu Second Brain thiếu)
  5. Rank atoms theo DIKW layer: Stories (W) > Insights (K) > Frameworks (K) > Concepts (I)
- **Output**: Research brief + injected atoms
- **POKA-YOKE Gate**: Đủ evidence, expert có credentials, atoms verified

### Phase 3: Hook Engineering
- **Agent**: hook-agent
- **Input**: Idea brief + Research brief
- **Process**:
  1. Chọn formula từ 15 hook formulas (`02-content-factory/engine/hook-formulas.md`)
  2. Check rotation: không dùng cùng formula 2 lần trong 3 bài
  3. Viết 3 phiên bản, chấm điểm, chọn tốt nhất
  4. Đọc `02-content-factory/standards/vivid-library.md` → chọn vivid anchor
- **Output**: Hook (câu hook + 2 câu promise + authority tease)
- **POKA-YOKE Gate**: Score >= 8/10, Sting Layer 3, rotation check

### Phase 4: Structure Design
- **Agent**: structure-agent
- **Input**: Idea brief + Research + Hook
- **Process**:
  1. Thiết kế 5-part structure: Hook → Story → Deep Dive → Framework → Closing
  2. Phân bổ cảm xúc: empathy → tension → insight → action → hope
  3. **Chỉ định atoms từ Second Brain inject vào section nào**
- **Output**: Outline chi tiết
- **POKA-YOKE Gate**: 5 parts, empathy first, word allocation

### Phase 5: Writing (Voice DNA)
- **Agent**: writing-agent
- **Input**: Outline + Research + Atoms
- **Process**:
  1. **Đọc `02-content-factory/personas/[user]/voice-dna.yaml`** → áp dụng pronouns, fillers, parentheticals, tone
  2. Inject atoms: Stories → dùng trực tiếp, Insights → tái diễn giải theo voice
  3. Viết theo Anti-AI rules (`02-content-factory/standards/anti-ai-patterns.md`)
  4. Thêm Killer Statements, Concrete Imagery, Reader Engagement
  5. **Nếu không có atom liên quan → bỏ qua, KHÔNG BỊA**
- **Output**: Draft bài viết
- **POKA-YOKE Gate**: Voice DNA 100%, Anti-AI 100%, min 3 vivid images

### Phase 6: Quality Assurance
- **Agent**: quality-check-agent
- **Input**: Draft
- **Process**:
  1. Đọc `02-content-factory/engine/scoring-framework.md` → áp dụng custom auto-fail rules
  2. Chấm điểm theo scoring framework (4 sections)
  3. Check atom attribution (nếu dùng atom, phải trung thực)
  4. **Verify: Có dữ liệu từ Second Brain được sử dụng? (nếu Phase 0 tìm thấy atoms)**
- **Output**: Quality report + score
- **POKA-YOKE Gate**: Score >= threshold, zero auto-fail

### Phase 7: Polish & Format
- **Agent**: format-agent
- **Input**: Approved draft + Quality report
- **Process**:
  1. Format paragraphs, breaks, bold
  2. Log production
  3. Check pillar diversity
- **Output**: Final post (ready to publish)
- **POKA-YOKE Gate**: Formatting rules, diversity check

---

## Rollback Rules

| Verdict | Action |
|:---|:---|
| Phase 6 REVISE (80-94) | → Quay Phase 5, max 3 retries |
| Phase 6 FAIL (<80) | → Quay Phase 1/2, escalate |
| Phase 3 Hook < 8 | → Retry hook, max 2 retries |
| Phase 2 insufficient evidence | → Research thêm, max 2 retries |

---

## Execution Modes

| Mode | Description |
|:---|:---|
| **Single Post** | 1 post, Phase 0 + đầy đủ 7 phases |
| **Batch** | N posts, Phase 0 tất cả trước → sequential phases sau |
| **Quick Draft** | Phase 0 + Skip Phase 6 (QA), output = draft chưa review |
