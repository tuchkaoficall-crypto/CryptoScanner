CRYPTO SCANNER - Инструкция
==========================

ЧТО ДЕЛАЕТ:
- Сканирует ВСЕ диски (включая скрытые файлы и папки)
- Ищет wallet.dat, keystore файлы, .bitcoin/.ethereum папки
- Ищет seed-фразы и приватные ключи в текстовых файлах
- Ищет Bitcoin/Ethereum адреса по regex паттернам
- Проверяет ключевые слова: bitcoin, seed, mnemonic, private key и т.д.
- Сохраняет отчёт в TXT и JSON

КАК ЗАПУСТИТЬ (2 варианта):

--- Вариант 1: Если есть Python ---
1. Установите Python 3.8 (для Win7): https://www.python.org/downloads/release/python-3810/
2. Запустите build_exe.bat от имени Администратора
3. Готовый exe будет в папке dist\CryptoScanner.exe
4. Запустите CryptoScanner.exe от имени Администратора

--- Вариант 2: Запуск напрямую через Python ---
1. Установите Python 3.8
2. Запустите: python crypto_scanner.py
   (от имени Администратора для полного доступа)

ВАЖНО:
- Запускайте ОБЯЗАТЕЛЬНО от имени Администратора
  (правая кнопка → "Запуск от имени администратора")
- Сканирование может занять 30-60 минут в зависимости от размера диска
- Результаты сохраняются рядом с exe файлом:
  crypto_scan_ДАТА_ВРЕМЯ.txt  — читаемый отчёт
  crypto_scan_ДАТА_ВРЕМЯ.json — полный отчёт в JSON

ЧТО ИЩЕМ:
- Файлы: wallet.dat, keystore, seed.txt, private.key и др.
- Папки: .bitcoin, .ethereum, Electrum, Exodus и др.
- Слова в файлах: seed phrase, private key, mnemonic, bitcoin и др.
- Паттерны: Bitcoin адреса, Ethereum адреса, WIF ключи, hex ключи
- BIP39 слова (seed-фразы из 12/24 слов)

Python 3.8 для Windows 7 (32-bit):
https://www.python.org/ftp/python/3.8.10/python-3.8.10.exe

Python 3.8 для Windows 7 (64-bit):
https://www.python.org/ftp/python/3.8.10/python-3.8.10-amd64.exe
