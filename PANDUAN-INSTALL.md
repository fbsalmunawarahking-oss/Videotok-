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
