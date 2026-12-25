---
name: threejs-blender
description: Buat model 3D dengan Blender dan paparkan di web dengan Three.js. Guna bila user sebut Three.js, Blender, model 3D, fail .glb atau paparan produk 3D.
---

# Three.js + Blender

Balas dalam bahasa user (biasanya Melayu).

## Pasang
Perlukan Node.js 20.19+ atau 22.12+, dan Python 3.13.

```bash
npm install three && npm install -D vite
python3.13 -m venv .venv && .venv/bin/pip install bpy==5.3.1
```

Masukkan `.venv/`, `node_modules/` dan `dist/` dalam `.gitignore`.

## Aliran
1. Salin `templates/buat_model.py` ke `blender/`, `templates/main.js` ke `src/`, `templates/index.html` ke akar projek. Buat folder `public/`.
2. Ubah skrip Blender ikut objek yang user nak, lepas tu jalankan `.venv/bin/python blender/buat_model.py`. Ia hasilkan `public/botol.glb`. Kalau nama fail ditukar, tukar juga dalam `main.js`.
3. `npx vite` untuk paparan, `npx vite build` untuk hasilkan `dist/`.
4. Semak dengan screenshot (Playwright, Chromium dengan `--enable-unsafe-swiftshader` kalau tiada GPU) sebelum kata siap.

## Nota
- `bpy` ialah Blender tanpa antara muka. Untuk GUI, user muat turun dari blender.org.
- Warna nampak pudar: guna `ACESFilmicToneMapping` dengan exposure sekitar 0.8 (dah ada dalam templat).
