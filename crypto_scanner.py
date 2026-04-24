#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CryptoScanner - сканер криптовалютных файлов и данных
Сканирует все диски на наличие кошельков, seed-фраз, приватных ключей
"""

import os
import sys
import re
import json
import datetime
import ctypes
import string
from pathlib import Path

# ─── Ключевые слова для поиска в текстовых файлах ───────────────────────────

SEED_WORDS_SAMPLE = [
    "abandon", "ability", "able", "about", "above", "absent", "absorb",
    "abstract", "absurd", "abuse", "access", "accident", "account", "accuse",
    "achieve", "acid", "acoustic", "acquire", "across", "act", "action",
    "actor", "actress", "actual", "adapt", "add", "addict", "address",
    "adjust", "admit", "adult", "advance", "advice", "aerobic", "afford",
    "afraid", "again", "agent", "agree", "ahead", "aim", "air", "airport",
    "aisle", "alarm", "album", "alcohol", "alert", "alien", "all", "alley",
    "allow", "almost", "alone", "alpha", "already", "also", "alter", "always",
    "amateur", "amazing", "among", "amount", "amused", "analyst", "anchor",
    "ancient", "anger", "angle", "angry", "animal", "ankle", "announce",
    "annual", "another", "answer", "antenna", "antique", "anxiety", "any",
    "apart", "apology", "appear", "apple", "approve", "april", "arch",
    "arctic", "area", "arena", "argue", "arm", "armed", "armor", "army",
    "around", "arrange", "arrest", "arrive", "arrow", "art", "artefact",
    "artist", "artwork", "ask", "aspect", "assault", "asset", "assist",
    "assume", "asthma", "athlete", "atom", "attack", "attend", "attitude",
    "attract", "auction", "audit", "august", "aunt", "author", "auto",
    "autumn", "average", "avocado", "avoid", "awake", "aware", "away",
    "awesome", "awful", "awkward", "axis",
]

CRYPTO_KEYWORDS_CONTENT = [
    # Seed / мнемоника
    "seed phrase", "seed words", "mnemonic", "recovery phrase", "backup phrase",
    "secret phrase", "wallet seed", "12 words", "24 words", "bip39", "bip 39",
    # Приватные ключи
    "private key", "privkey", "priv key", "secret key", "wif key",
    "-----begin", "-----end",  # PEM форматы
    # Кошельки
    "wallet.dat", "keystore", "UTC--", "electrum", "bitcoin core",
    "metamask", "exodus", "jaxx", "coinbase", "binance", "kraken",
    # Монеты
    "bitcoin", "ethereum", "litecoin", "dogecoin", "monero", "ripple",
    "cardano", "solana", "polkadot", "chainlink", "uniswap", "tether",
    "usdt", "usdc", "bnb", "xrp", "ada", "dot", "link", "uni",
    # Адреса (паттерны)
    "1bitcoin", "3bitcoin", "bc1",
    # Биржи и сервисы
    "localbitcoins", "bitfinex", "bitstamp", "huobi", "okex", "ftx",
    "blockchain.info", "blockchair", "etherscan",
    # Общее
    "crypto", "cryptocurrency", "satoshi", "nakamoto", "defi", "nft",
    "passphrase", "password hint", "холодный кошелек", "горячий кошелек",
    "приватный ключ", "сид фраза", "мнемоника", "кошелек", "биткоин",
    "эфириум", "крипта", "криптовалюта",
]

# Паттерны для regex поиска
REGEX_PATTERNS = {
    "Bitcoin_address_legacy":   r'\b[13][a-km-zA-HJ-NP-Z1-9]{25,34}\b',
    "Bitcoin_address_bech32":   r'\bbc1[a-z0-9]{39,59}\b',
    "Ethereum_address":         r'\b0x[a-fA-F0-9]{40}\b',
    "WIF_private_key":          r'\b[5KL][1-9A-HJ-NP-Za-km-z]{50,51}\b',
    "Hex_private_key_64":       r'\b[a-fA-F0-9]{64}\b',
    "Mnemonic_12_words":        r'\b(?:[a-z]+\s){11}[a-z]+\b',
    "Mnemonic_24_words":        r'\b(?:[a-z]+\s){23}[a-z]+\b',
    "Electrum_seed":            r'\b[a-z]+(?:\s[a-z]+){11,23}\b',
    "PEM_private_key":          r'-----BEGIN (?:EC |RSA )?PRIVATE KEY-----',
    "Keystore_UTC":             r'UTC--\d{4}-\d{2}-\d{2}',
}

# Имена файлов для поиска (точные совпадения и паттерны)
TARGET_FILENAMES = [
    "wallet.dat", "wallet.json", "wallet.txt", "wallet.key",
    "keystore", "key.json", "keys.json", "private.key", "private_key.txt",
    "seed.txt", "seed.json", "mnemonic.txt", "recovery.txt", "backup.txt",
    "bitcoin.conf", "electrum.dat", "electrum.json",
    "ethereum.json", "eth_wallet.json",
    "passwords.txt", "password.txt", "pass.txt", "creds.txt",
    "secret.txt", "secrets.txt", "keys.txt", "key.txt",
    "crypto.txt", "btc.txt", "eth.txt",
    ".bitcoin", ".ethereum", ".electrum", ".monero",
]

TARGET_FILENAME_PATTERNS = [
    r'wallet',
    r'keystore',
    r'private.*key',
    r'seed',
    r'mnemonic',
    r'bitcoin',
    r'ethereum',
    r'electrum',
    r'crypto',
    r'btc',
    r'eth.*wallet',
    r'UTC--\d{4}',
]

# Расширения текстовых файлов для сканирования содержимого
TEXT_EXTENSIONS = {
    '.txt', '.log', '.csv', '.json', '.xml', '.ini', '.cfg', '.conf',
    '.dat', '.key', '.pem', '.asc', '.gpg', '.wallet', '.bak',
    '.md', '.rst', '.html', '.htm', '.py', '.js', '.ts', '.sql',
    '.env', '.properties', '.yaml', '.yml', '.toml',
    '',  # файлы без расширения
}

# Папки которые точно стоит проверить
PRIORITY_PATHS = [
    r"AppData\Roaming\Bitcoin",
    r"AppData\Roaming\Electrum",
    r"AppData\Roaming\Ethereum",
    r"AppData\Roaming\Monero",
    r"AppData\Roaming\Exodus",
    r"AppData\Roaming\Jaxx",
    r"AppData\Roaming\Coinomi",
    r"AppData\Roaming\Atomic",
    r"AppData\Roaming\Guarda",
    r"AppData\Local\Ethereum",
    r"AppData\Local\Programs\Exodus",
    r"Documents and Settings",
    r"Desktop",
    r"Documents",
    r"Downloads",
]

# Папки которые пропускаем (системные, бесполезные)
SKIP_DIRS = {
    "windows", "winnt", "system32", "syswow64", "winsxs",
    "$recycle.bin", "system volume information", "recovery",
    "perflogs", "programdata\\microsoft", "windows\\installer",
    "windows\\assembly", "windows\\microsoft.net",
    "node_modules", "__pycache__", ".git",
}

MAX_FILE_SIZE_MB = 50  # не читаем файлы больше 50 МБ
RESULTS = []
STATS = {"scanned_files": 0, "scanned_dirs": 0, "errors": 0, "found": 0}


def log(msg):
    ts = datetime.datetime.now().strftime("%H:%M:%S")
    print(f"[{ts}] {msg}")


def should_skip_dir(path_str):
    lower = path_str.lower()
    for skip in SKIP_DIRS:
        if skip in lower:
            return True
    return False


def get_all_drives():
    """Получить все доступные диски в Windows"""
    drives = []
    bitmask = ctypes.windll.kernel32.GetLogicalDrives()
    for letter in string.ascii_uppercase:
        if bitmask & 1:
            drive = f"{letter}:\\"
            drives.append(drive)
        bitmask >>= 1
    return drives


def add_result(category, path, detail="", line_num=None, snippet=""):
    entry = {
        "category": category,
        "path": str(path),
        "detail": detail,
        "line": line_num,
        "snippet": snippet[:200] if snippet else "",
        "time": datetime.datetime.now().isoformat(),
    }
    RESULTS.append(entry)
    STATS["found"] += 1
    loc = f":{line_num}" if line_num else ""
    log(f"  [НАЙДЕНО] [{category}] {path}{loc} — {detail}")


def check_filename(filepath):
    """Проверяем имя файла/папки на совпадение с целевыми"""
    name = filepath.name.lower()
    
    # Точные совпадения
    if name in TARGET_FILENAMES:
        add_result("Целевой файл", filepath, f"Имя файла: {filepath.name}")
        return True
    
    # Паттерны
    for pattern in TARGET_FILENAME_PATTERNS:
        if re.search(pattern, name, re.IGNORECASE):
            add_result("Файл по паттерну", filepath, f"Паттерн: {pattern}")
            return True
    
    return False


def scan_text_content(filepath):
    """Сканируем содержимое текстового файла"""
    try:
        size_mb = filepath.stat().st_size / (1024 * 1024)
        if size_mb > MAX_FILE_SIZE_MB:
            return
        
        # Пробуем разные кодировки
        content = None
        for enc in ['utf-8', 'cp1251', 'latin-1', 'cp1252']:
            try:
                content = filepath.read_text(encoding=enc, errors='ignore')
                break
            except Exception:
                continue
        
        if not content:
            return
        
        content_lower = content.lower()
        lines = content.splitlines()
        
        # Проверяем ключевые слова
        for keyword in CRYPTO_KEYWORDS_CONTENT:
            if keyword.lower() in content_lower:
                # Найдём строку с этим словом
                for i, line in enumerate(lines, 1):
                    if keyword.lower() in line.lower():
                        add_result(
                            "Ключевое слово",
                            filepath,
                            f"Слово: '{keyword}'",
                            line_num=i,
                            snippet=line.strip()
                        )
                        break  # одно совпадение на ключевое слово
        
        # Regex паттерны
        for pattern_name, pattern in REGEX_PATTERNS.items():
            matches = list(re.finditer(pattern, content))
            for match in matches[:3]:  # максимум 3 совпадения на паттерн
                # Найдём номер строки
                line_num = content[:match.start()].count('\n') + 1
                snippet = match.group(0)
                # Маскируем часть для безопасности при выводе
                masked = snippet[:6] + "..." + snippet[-4:] if len(snippet) > 12 else snippet
                add_result(
                    f"Regex: {pattern_name}",
                    filepath,
                    f"Паттерн: {pattern_name}",
                    line_num=line_num,
                    snippet=masked
                )
        
        # Проверка на seed-фразу (12/24 слова из BIP39)
        words_in_file = set(re.findall(r'\b[a-z]{3,8}\b', content_lower))
        seed_matches = words_in_file.intersection(set(SEED_WORDS_SAMPLE))
        if len(seed_matches) >= 8:
            add_result(
                "Возможная seed-фраза",
                filepath,
                f"Найдено {len(seed_matches)} BIP39 слов в файле",
                snippet=", ".join(list(seed_matches)[:12])
            )
    
    except PermissionError:
        pass
    except Exception as e:
        STATS["errors"] += 1


def scan_directory(root_path):
    """Рекурсивное сканирование директории"""
    try:
        root = Path(root_path)
        if not root.exists():
            return
        
        log(f"Сканирую: {root_path}")
        
        for dirpath, dirnames, filenames in os.walk(root_path, followlinks=False):
            STATS["scanned_dirs"] += 1
            
            # Фильтруем папки которые пропускаем
            dirnames[:] = [
                d for d in dirnames
                if not should_skip_dir(os.path.join(dirpath, d))
            ]
            
            # Включаем скрытые папки (os.walk их включает по умолчанию)
            
            for filename in filenames:
                filepath = Path(dirpath) / filename
                STATS["scanned_files"] += 1
                
                if STATS["scanned_files"] % 1000 == 0:
                    log(f"  Обработано файлов: {STATS['scanned_files']}, найдено: {STATS['found']}")
                
                try:
                    # Проверяем имя файла
                    name_matched = check_filename(filepath)
                    
                    # Сканируем содержимое текстовых файлов
                    ext = filepath.suffix.lower()
                    if ext in TEXT_EXTENSIONS:
                        scan_text_content(filepath)
                    
                    # Для .dat файлов тоже проверяем (wallet.dat и т.д.)
                    if ext == '.dat':
                        scan_text_content(filepath)
                        
                except PermissionError:
                    pass
                except Exception:
                    STATS["errors"] += 1
    
    except PermissionError:
        log(f"  Нет доступа: {root_path}")
    except Exception as e:
        log(f"  Ошибка при сканировании {root_path}: {e}")
        STATS["errors"] += 1


def save_results(output_dir):
    """Сохраняем результаты в файлы"""
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # JSON отчёт
    json_path = os.path.join(output_dir, f"crypto_scan_{ts}.json")
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump({
            "scan_time": ts,
            "stats": STATS,
            "results": RESULTS
        }, f, ensure_ascii=False, indent=2)
    
    # Текстовый отчёт
    txt_path = os.path.join(output_dir, f"crypto_scan_{ts}.txt")
    with open(txt_path, 'w', encoding='utf-8') as f:
        f.write(f"CRYPTO SCANNER REPORT\n")
        f.write(f"Дата сканирования: {ts}\n")
        f.write(f"{'='*60}\n\n")
        f.write(f"СТАТИСТИКА:\n")
        f.write(f"  Просканировано файлов: {STATS['scanned_files']}\n")
        f.write(f"  Просканировано папок:  {STATS['scanned_dirs']}\n")
        f.write(f"  Найдено совпадений:    {STATS['found']}\n")
        f.write(f"  Ошибок доступа:        {STATS['errors']}\n\n")
        f.write(f"{'='*60}\n\n")
        f.write(f"НАЙДЕННЫЕ ФАЙЛЫ И ДАННЫЕ:\n\n")
        
        # Группируем по категориям
        by_category = {}
        for r in RESULTS:
            cat = r["category"]
            by_category.setdefault(cat, []).append(r)
        
        for cat, items in sorted(by_category.items()):
            f.write(f"\n[{cat.upper()}] — {len(items)} совпадений\n")
            f.write(f"{'-'*50}\n")
            for item in items:
                loc = f":{item['line']}" if item['line'] else ""
                f.write(f"  Файл:    {item['path']}{loc}\n")
                f.write(f"  Деталь:  {item['detail']}\n")
                if item['snippet']:
                    f.write(f"  Фрагмент: {item['snippet']}\n")
                f.write(f"\n")
    
    return txt_path, json_path


def main():
    print("=" * 60)
    print("  CRYPTO SCANNER v1.0")
    print("  Поиск криптовалютных файлов и данных")
    print("=" * 60)
    print()
    
    # Определяем куда сохранять результаты
    output_dir = os.path.dirname(os.path.abspath(sys.argv[0]))
    
    # Получаем все диски
    drives = get_all_drives()
    log(f"Найдены диски: {', '.join(drives)}")
    
    # Сначала сканируем приоритетные пути
    log("\n--- ПРИОРИТЕТНОЕ СКАНИРОВАНИЕ ---")
    for drive in drives:
        users_dir = os.path.join(drive, "Users")
        if os.path.exists(users_dir):
            for user in os.listdir(users_dir):
                user_path = os.path.join(users_dir, user)
                if os.path.isdir(user_path):
                    for priority in PRIORITY_PATHS:
                        full_path = os.path.join(user_path, priority)
                        if os.path.exists(full_path):
                            log(f"Приоритетный путь найден: {full_path}")
                            scan_directory(full_path)
        
        # Windows XP стиль
        docs_dir = os.path.join(drive, "Documents and Settings")
        if os.path.exists(docs_dir):
            scan_directory(docs_dir)
    
    # Полное сканирование всех дисков
    log("\n--- ПОЛНОЕ СКАНИРОВАНИЕ ДИСКОВ ---")
    for drive in drives:
        log(f"\nСканирую диск: {drive}")
        scan_directory(drive)
    
    # Сохраняем результаты
    log("\n--- СОХРАНЕНИЕ РЕЗУЛЬТАТОВ ---")
    txt_path, json_path = save_results(output_dir)
    
    print()
    print("=" * 60)
    print(f"  СКАНИРОВАНИЕ ЗАВЕРШЕНО")
    print(f"  Файлов просканировано: {STATS['scanned_files']}")
    print(f"  Найдено совпадений:    {STATS['found']}")
    print(f"  Отчёт (текст): {txt_path}")
    print(f"  Отчёт (JSON):  {json_path}")
    print("=" * 60)
    input("\nНажмите Enter для выхода...")


if __name__ == "__main__":
    # Запрашиваем права администратора если нет
    try:
        is_admin = ctypes.windll.shell32.IsUserAnAdmin()
    except Exception:
        is_admin = False
    
    if not is_admin:
        print("ВНИМАНИЕ: Запустите от имени Администратора для полного доступа!")
        print("Продолжаем без прав администратора...\n")
    
    main()
