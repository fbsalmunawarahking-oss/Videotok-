# Install Android Studio dan Flutter (Windows)

## 1. Android Studio
- [ ] Muat turun dari https://developer.android.com/studio
- [ ] Jalankan installer, pilih **Standard** setup
- [ ] More Actions > SDK Manager > SDK Tools: tick **Android SDK Command-line Tools (latest)**, tekan Apply
- [ ] Plugins: pasang **Flutter** (Dart masuk sekali), restart

## 2. Flutter
- [ ] Pasang Git: https://git-scm.com/download/win
- [ ] Muat turun Flutter SDK: https://docs.flutter.dev/get-started
- [ ] Extract ke `C:\dev\flutter` (jangan dalam Program Files)
- [ ] Edit environment variables > Path: tambah `C:\dev\flutter\bin`

## 3. Semak (PowerShell baru)

    flutter doctor --android-licenses
    flutter doctor

- [ ] Taip `y` untuk setiap lesen
- Tanda ✗ pada Visual Studio boleh diabaikan kalau cuma buat app Android

## Test app
Telefon Android dengan USB debugging lebih ringan daripada emulator.

## Three.js dan Blender

Perlukan Node.js 20.19+ atau 22.12+, dan Python 3.13 (untuk pakej `bpy`, iaitu Blender sebagai modul Python).

```bash
npm install                      # Three.js dan Vite
python3.13 -m venv .venv
.venv/bin/pip install bpy==5.3.1 # Windows: .venv\Scripts\pip
npm run model                    # Blender bina public/botol.glb
npm run dev                      # buka alamat yang dipaparkan
```

Di Windows, jalankan `.venv\Scripts\python blender/buat_model.py` sebagai ganti `npm run model`.

Kalau nak aplikasi Blender dengan antara muka (GUI), muat turun dari https://www.blender.org/download/.
