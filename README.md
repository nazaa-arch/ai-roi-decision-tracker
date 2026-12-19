# ai-roi-decision-tracker

[![CI](https://github.com/nazaa-arch/ai-roi-decision-tracker/actions/workflows/ci.yml/badge.svg)](https://github.com/nazaa-arch/ai-roi-decision-tracker/actions/workflows/ci.yml) ![Update](https://img.shields.io/badge/label-update%20%7C%202026--12--19-2ea44f) ![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)

> **AI ROI & Decision-Workflow Readiness Tracker** — TypeScript/Next.js dashboard and zero-dependency Python CLI mapping team decision workflows, human-in-the-loop (HITL) checkpoints, and pre/post-AI business ROI.

## Tujuan

Hampir 80% inisiatif AI gagal bukan karena modelnya, melainkan karena organisasi tidak mendesain ulang alur keputusan, kepemilikan proses, dan tata kelola KPI. Proyek ini membantu tim mengukur kesiapan organisasi serta menghitung penghematan jam kerja, penurunan *rework*, *payback period*, dan ROI tahunan secara terukur.

## Fitur Utama

- **Decision-Workflow Readiness Scoring**: Bobot kesiapan lintas 4 pilar (`workflow_redesign` 35%, `leadership_alignment` 25%, `governance_ownership` 20%, `data_feedback_loop` 20%).
- **Anti-Pattern Risk Detection**: Mendeteksi otomatis langkah berisiko tinggi tanpa gerbang HITL, langkah tanpa pemilik keputusan (*owner*), dan otomatisasi proses usang tanpa *workflow redesign*.
- **Pre/Post-AI ROI Calculator**: Menghitung jam kerja terhemat per bulan, reduksi rework, *net monthly benefit*, *payback period*, dan *annualized ROI %*.
- **Next.js Interactive Dashboard & API**: Slider kesiapan interaktif di `/` dan endpoint `POST /api/evaluate`.

## Cara Instalasi & Penggunaan

### 1. Python CLI (Zero Dependencies)

```bash
# Buat file contoh asesmen workflow
python -m ai_roi_tracker.cli sample -o workflow.json

# Evaluasi ROI dan kesiapan dalam format JSON atau Markdown brief
python -m ai_roi_tracker.cli evaluate workflow.json --format md
```

### 2. Next.js / TypeScript Dashboard

```bash
npm install
npm run dev
```

### 3. Menjalankan Unit Tests

```bash
python -m unittest discover -s tests -v
```

## Lisensi

Proyek ini menggunakan lisensi [MIT](LICENSE).
