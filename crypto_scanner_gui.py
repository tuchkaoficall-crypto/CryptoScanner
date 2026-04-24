#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CryptoScanner GUI v2.0
Поиск криптовалютных файлов, seed-фраз и приватных ключей
"""

import os, sys, re, json, datetime, ctypes, string, threading, queue, time
import multiprocessing
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path

# ─── Темы ────────────────────────────────────────────────────────────────────
THEMES = {
    "Dark Hacker": {
        "bg":         "#0d0d0d",
        "bg2":        "#141414",
        "bg3":        "#1a1a1a",
        "panel":      "#111111",
        "accent":     "#00ff41",
        "accent2":    "#00cc33",
        "accent3":    "#005500",
        "text":       "#00ff41",
        "text2":      "#aaffaa",
        "text_dim":   "#336633",
        "warn":       "#ffaa00",
        "danger":     "#ff3333",
        "found":      "#00ffff",
        "border":     "#003300",
        "btn":        "#003300",
        "btn_hover":  "#005500",
        "scrollbar":  "#003300",
        "font_main":  ("Consolas", 10),
        "font_title": ("Consolas", 14, "bold"),
        "font_mono":  ("Consolas", 9),
    },
    "Midnight Blue": {
        "bg":         "#0a0e1a",
        "bg2":        "#0f1525",
        "bg3":        "#141c30",
        "panel":      "#0c1220",
        "accent":     "#4fc3f7",
        "accent2":    "#29b6f6",
        "accent3":    "#0d2a3d",
        "text":       "#e0f0ff",
        "text2":      "#90caf9",
        "text_dim":   "#2a4a6a",
        "warn":       "#ffb74d",
        "danger":     "#ef5350",
        "found":      "#80cbc4",
        "border":     "#1a3a5c",
        "btn":        "#0d2a3d",
        "btn_hover":  "#1a4a6a",
        "scrollbar":  "#1a3a5c",
        "font_main":  ("Segoe UI", 10),
        "font_title": ("Segoe UI", 14, "bold"),
        "font_mono":  ("Consolas", 9),
    },
    "Cyberpunk": {
        "bg":         "#0a0010",
        "bg2":        "#100020",
        "bg3":        "#150030",
        "panel":      "#0d0018",
        "accent":     "#ff00ff",
        "accent2":    "#cc00cc",
        "accent3":    "#2d0040",
        "text":       "#ff80ff",
        "text2":      "#cc66cc",
        "text_dim":   "#440044",
        "warn":       "#ffff00",
        "danger":     "#ff0040",
        "found":      "#00ffff",
        "border":     "#330033",
        "btn":        "#2d0040",
        "btn_hover":  "#440055",
        "scrollbar":  "#330033",
        "font_main":  ("Consolas", 10),
        "font_title": ("Consolas", 14, "bold"),
        "font_mono":  ("Consolas", 9),
    },
    "Light Pro": {
        "bg":         "#f5f5f5",
        "bg2":        "#ffffff",
        "bg3":        "#eeeeee",
        "panel":      "#fafafa",
        "accent":     "#1565c0",
        "accent2":    "#1976d2",
        "accent3":    "#bbdefb",
        "text":       "#212121",
        "text2":      "#424242",
        "text_dim":   "#9e9e9e",
        "warn":       "#e65100",
        "danger":     "#c62828",
        "found":      "#00695c",
        "border":     "#e0e0e0",
        "btn":        "#bbdefb",
        "btn_hover":  "#90caf9",
        "scrollbar":  "#bdbdbd",
        "font_main":  ("Segoe UI", 10),
        "font_title": ("Segoe UI", 14, "bold"),
        "font_mono":  ("Consolas", 9),
    },
}

DEFAULT_CONFIG = {
    "theme": "Dark Hacker",
    "priority_paths": [
        r"AppData\Roaming\Bitcoin",
        r"AppData\Roaming\Electrum",
        r"AppData\Roaming\Ethereum",
        r"AppData\Roaming\Monero",
        r"AppData\Roaming\Exodus",
        r"AppData\Roaming\Jaxx",
        r"AppData\Roaming\Coinomi",
        r"AppData\Roaming\Atomic",
        r"AppData\Roaming\Guarda",
        r"AppData\Roaming\Wasabi Wallet",
        r"AppData\Roaming\Sparrow",
        r"AppData\Roaming\Specter",
        r"AppData\Local\Ethereum",
        r"AppData\Local\Programs\Exodus",
        r"AppData\Local\Coinomi",
        r"Desktop",
        r"Documents",
        r"Downloads",
    ],
    "custom_paths": [],
    "max_file_size_mb": 50,
    "scan_hidden": True,
    "skip_system_dirs": True,
    "output_dir": "",
    "scan_drives": [],
    "extra_keywords": [],
    "extra_extensions": [],
}

CONFIG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.json")

# ─── Полный BIP39 словарь (2048 слов) ────────────────────────────────────────
BIP39_WORDLIST = """abandon ability able about above absent absorb abstract absurd abuse access accident
account accuse achieve acid acoustic acquire across act action actor actress actual adapt add addict
address adjust admit adult advance advice aerobic afford afraid again age agent agree ahead aim air
airport aisle alarm album alcohol alert alien all alley allow almost alone alpha already also alter
always amateur amazing among amount amused analyst anchor ancient anger angle angry animal ankle
announce annual another answer antenna antique anxiety any apart apology appear apple approve april
arch arctic area arena argue arm armed armor army around arrange arrest arrive arrow art artefact
artist artwork ask aspect assault asset assist assume asthma athlete atom attack attend attitude
attract auction audit august aunt author auto autumn average avocado avoid awake aware away awesome
awful awkward axis baby bachelor bacon badge bag balance balcony ball bamboo banana banner bar barely
bargain barrel base basic basket battle beach bean beauty because become beef before begin behave
behind believe below belt bench benefit best betray better between beyond bicycle bid bike bind
biology bird birth bitter black blade blame blanket blast bleak bless blind blood blossom blouse
blue blur blush board boat body boil bomb bone book boost border boring borrow boss bottom bounce
box boy bracket brain brand brave bread breeze brick bridge brief bright bring brisk broccoli broken
bronze broom brother brown brush bubble buddy budget buffalo build bulb bulk bullet bundle bunker
burden burger burst bus business busy butter buyer buzz cabbage cabin cable cactus cage cake call
calm camera camp can canal cancel candy cannon canvas canyon capable capital captain car carbon card
cargo carpet carry cart case cash casino castle casual cat catalog catch category cattle caught cause
caution cave ceiling celery cement census chair chaos chapter charge chase chat cheap check cheese
chef cherry chest chicken chief child chimney choice choose chronic chuckle chunk cigar cinnamon
circle citizen city civil claim clap clarify claw clay clean clerk clever click client cliff climb
clinic clip clock clog close cloth cloud clown club clump cluster clutch coach coast coconut code
coffee coil coin collect color column combine come comfort comic common company concert conduct
confirm congress connect consider control convince cook cool copper copy coral core corn correct
cost cotton couch country couple course cousin cover coyote crack cradle craft cram crane crash
crater crawl crazy cream credit creek crew cricket crime crisp critic cross crouch crowd crucial
cruel cruise crumble crunch crush cry crystal cube culture cup cupboard curious current curtain
curve cushion custom cute cycle dad damage damp dance danger daring dash daughter dawn day deal
debate debris decade december decide decline decorate decrease deer defense define defy degree
delay deliver demand demise denial dentist deny depart depend deposit depth deputy derive describe
desert design desk despair destroy detail detect develop device devote diagram dial diamond diary
dice diesel diet differ digital dignity dilemma dinner dinosaur direct dirt disagree discover
disease dish dismiss disorder display distance divert divide divorce dizzy doctor document dog
doll dolphin domain donate donkey donor door dose double dove draft dragon drama drastic draw
dream dress drift drill drink drip drive drop drum dry duck dumb dune during dust dutch duty
dwarf dynamic eager eagle early earn earth easily east easy echo ecology edge edit educate effort
egg eight either elbow elder electric elegant element elephant elevator elite else embark embody
embrace emerge emotion employ empower empty enable enact endless endorse enemy engage engine
enhance enjoy enlist enough enrich enroll ensure enter entire entry envelope episode equal equip
era erase erosion error erupt escape essay essence estate eternal ethics evidence evil evoke
evolve exact example excess exchange excite exclude exercise exhaust exhibit exile exist exit
exotic expand expire explain expose express extend extra eye fable face faculty fade faint faith
fall false fame family famous fan fancy fantasy far fashion fat fatal father fatigue fault favorite
feature february federal fee feed feel feet fellow felt fence festival fetch fever few fiber
fiction field figure file film filter final find fine finger finish fire firm first fiscal fish
fit fitness fix flag flame flash flat flavor flee flight flip float flock floor flower fluid flush
fly foam focus fog foil follow food foot force forest forget fork fortune forum forward fossil
foster found fox fragile frame frequent fresh friend fringe frog front frost frown frozen fruit
fuel fun funny furnace fury future gadget gain galaxy gallery game gap garbage garden garlic
garment gas gasp gate gather gauge gaze general genius genre gentle genuine gesture ghost giant
gift giggle ginger giraffe girl give glad glance glare glass glide glimpse globe gloom glory
glove glow glue goat goddess gold good goose gorilla gospel gossip govern gown grab grace grain
grant grape grasp grass gravity great green grid grief grit grocery group grow grunt guard guide
guilt guitar gun gym habit hair half hammer hamster hand happy harbor hard harsh harvest hat
have hawk hazard head health heart heavy hedgehog height hello helmet help hen hero hidden high
hill hint hip hire history hobby hockey hold hole holiday hollow home honey hood hope horn
hospital host hour hover hub huge human humble humor hundred hungry hunt hurdle hurry hurt
husband hybrid ice icon ignore ill illegal image imitate immense immune impact impose improve
impulse inbox income increase index indicate indoor industry infant inflict inform inhale inject
injury inmate inner innocent input inquiry insane insect inside inspire install intact interest
into invest invite involve iron island isolate issue item ivory jacket jaguar jar jazz jealous
jeans jelly jewel job join joke journey joy judge juice jump jungle junior junk just kangaroo
keen keep ketchup key kick kid kingdom kiss kit kitchen kite kitten kiwi knee knife knock know
lab ladder lady lake lamp language laptop large later laugh laundry lava law lawn lawsuit layer
lazy leader learn leave lecture left leg legal legend leisure lemon lend length lens leopard
lesson letter level liar liberty library license life lift light like limb limit link lion
liquid list little live lizard load loan lobster local lock logic lonely long loop lottery loud
lounge love loyal lucky luggage lumber lunar lunch luxury mad magic magnet maid main major make
mammal mango mansion manual maple marble march margin marine market marriage mask master match
material math matrix matter maximum maze meadow mean medal media melody melt member memory
mention menu mercy merge merit merry mesh message metal method middle midnight milk million
mimic mind minimum minor minute miracle miss mixed mixture mobile model modify mom monitor
monkey monster month moon moral more morning mosquito mother motion mound mouse move movie
much muffin mule multiply muscle museum mushroom music must mutual myself mystery naive name
napkin narrow nasty nature near neck need negative neglect neither nephew nerve nest network
news next nice night noble noise nominee noodle normal north notable note nothing notice novel
now nuclear number nurse nut oak obey object oblige obscure obtain ocean october odor off
offer office often oil okay old olive olympic omit once onion open option orange orbit orchard
order ordinary organ orient original orphan ostrich other outdoor outside oval over own oyster
ozone pace pack paddle page pair palace palm panda panel panic panther paper parade parent
park parrot party pass patch path patrol pause pave payment peace peanut peasant pelican pen
penalty pencil people pepper perfect permit person pet phone photo phrase physical piano picnic
picture piece pig pigeon pill pilot pink pioneer pipe pistol pitch pizza place planet plastic
plate play please pledge pluck plug plunge poem poet point polar pole police pond pony popular
portion position possible post potato pottery poverty powder power practice praise predict
prefer prepare present pretty prevent price pride primary print priority prison private prize
problem process produce profit program project promote proof property prosper protect proud
provide public pudding pull pulp pulse pumpkin punch pupil puppy purchase purity purpose push
put puzzle pyramid quality quantum quarter question quick quit quiz quote rabbit raccoon race
rack radar radio rage rail rain raise rally ramp ranch random range rapid rare rate rather
raven reach ready real reason rebel rebuild recall receive recipe record recycle reduce reflect
reform refuse region regret regular reject relax release relief rely remain remember remind
remove render renew rent reopen repair repeat replace report require rescue resemble resist
resource response result retire retreat return reunion reveal review reward rhythm ribbon rice
rich ride rifle right rigid ring riot ripple risk ritual rival river road roast robot robust
rocket romance roof rookie rotate rough round route royal rubber rude rug rule run runway
rural sad saddle sadness safe sail salad salmon salon salt salute same sample sand satisfy
satoshi sauce sausage save say scale scan scare scatter scene scheme scissors scorpion scout
scrap screen script scrub sea search season seat second secret section security seed seek
segment select sell seminar senior sense sentence series service session settle setup seven
shadow shaft shallow share shed shell sheriff shield shift shine ship shiver shock shoe shoot
shop short shoulder shove shrimp shrug shuffle shy sibling siege sight sign silent silk silly
silver similar simple since sing siren sister situate six size sketch skill skin skirt skull
slab slam sleep slender slice slide slight slim slogan slot slow slush small smart smile smoke
smooth snack snake snap sniff snow soap soccer social sock soda soft solar soldier solid
solution solve someone song soon sorry soul sound soup source south space spare spatial spawn
speak special speed sphere spice spider spike spin spirit split spoil sponsor spoon spray
spread spring spy square squeeze squirrel stable stadium staff stage stairs stamp stand start
state stay steak steel stem step stereo stick still sting stock stomach stone stop store
story stove strategy street strike strong struggle student stuff stumble style subject submit
subway success such sudden suffer sugar suggest suit summer sun sunny sunset super supply
supreme sure surface surge surprise sustain swallow swamp swap swear sweet swift swim swing
switch sword symbol symptom syrup table tackle tag tail talent tamper tank tape target task
tattoo taxi teach team tell ten tenant tennis tent term test text thank that theme then theory
there they thing this thought three thrive throw thumb thunder ticket tilt timber time tiny
tip tired title toast tobacco today together toilet token tomato tomorrow tone tongue tonight
tool tooth top topic topple torch tornado tortoise toss total tourist toward tower town toy
track trade traffic tragic train transfer trap trash travel tray treat tree trend trial tribe
trick trigger trim trip trophy trouble truck truly trumpet trust truth tube tuition tumble
tuna tunnel turkey turn turtle twelve twenty twice twin twist two type typical ugly umbrella
unable unaware uncle uncover under undo unfair unfold unhappy uniform unique universe unknown
unlock until unusual unveil update upgrade uphold upon upper upset urban usage use used useful
useless usual utility vacant vacuum vague valid valley valve van vanish vapor various vast
vault vehicle velvet vendor venture venue verb verify version very veteran viable vibrant
vicious victory video view village vintage violin virtual virus visa visit visual vital vivid
vocal voice void volcano volume vote voyage wage wagon wait walk wall walnut want warfare warm
warrior wash wasp waste water wave way wealth weapon wear weasel wedding weekend weird welcome
well west wet whale wheat wheel when where whip whisper wide width wife wild will win window
wine wing wink winner winter wire wisdom wise wish witness wolf woman wonder wood wool word
world worry worth wrap wreck wrestle wrist write wrong yard year yellow you young youth zebra
zero zone zoo""".split()

# ─── Ключевые слова ───────────────────────────────────────────────────────────
CRYPTO_KEYWORDS = [
    # Seed / мнемоника — только фразы, не одиночные слова
    "seed phrase","seed words","mnemonic","recovery phrase","backup phrase",
    "secret phrase","wallet seed","12 words","24 words","bip39","bip 39",
    "bip44","bip32","hd wallet","hierarchical deterministic",
    # Приватные ключи
    "private key","privkey","priv key","secret key","wif key","wif format",
    "compressed key","uncompressed key","master key","extended key",
    "xprv","xpub","zprv","zpub","yprv","ypub",
    "-----begin","-----begin ec private","-----begin rsa private",
    # Кошельки — специфичные названия приложений
    "wallet.dat","utc--","electrum","bitcoin core","bitcoin-qt",
    "metamask","exodus wallet","jaxx liberty","coinomi","atomic wallet",
    "guarda wallet","wasabi wallet","sparrow wallet","specter wallet",
    "mycelium","breadwallet","trust wallet","ledger live","ledger nano",
    "trezor suite","keepkey","coldcard","bitbox","safepal",
    # Биржи — только длинные/специфичные
    "binance","coinbase","kraken","bitfinex","bitstamp","huobi",
    "kucoin","bybit","localbitcoins","paxful",
    "blockchain.info","blockchair","etherscan","bscscan",
    # Монеты — только те что не являются обычными словами
    "bitcoin","ethereum","litecoin","dogecoin","monero","ripple",
    "cardano","solana","polkadot","uniswap","tether",
    "usdt","usdc","busd","avalanche","polygon","shiba",
    "stellar lumens","algorand","cosmos hub","hedera hashgraph",
    "filecoin","vechain","synthetix","sushiswap","yearn finance",
    "ethereum classic","bitcoin cash","bitcoin sv",
    "zcash","decred","kusama","substrate","terra luna","osmosis",
    # Технические термины — только фразы
    "passphrase","cold wallet","hot wallet","cold storage",
    "paper wallet","hardware wallet","software wallet",
    "multisig","multi-signature","threshold signature",
    "schnorr signature","taproot","segwit","bech32",
    "derivation path","m/44'","m/49'","m/84'","m/86'",
    "entropy","wordlist","word list",
    "api key","api secret","secret token","access token","auth token",
    # Русские — только специфичные фразы
    "приватный ключ","сид фраза","мнемоника","биткоин кошелек",
    "эфириум кошелек","криптовалюта","холодный кошелек","горячий кошелек",
    "резервная копия","секретная фраза","фраза восстановления",
    "приватник","сид фраза",
]

REGEX_PATTERNS = {
    # Адреса — очень специфичные паттерны, мало ложных срабатываний
    "Bitcoin_Legacy":    r'\b[13][a-km-zA-HJ-NP-Z1-9]{25,34}\b',
    "Bitcoin_Bech32":    r'\bbc1[a-z0-9]{39,59}\b',
    "Bitcoin_Bech32m":   r'\bbc1p[a-z0-9]{58}\b',
    "Ethereum_Address":  r'\b0x[a-fA-F0-9]{40}\b',
    "Monero_Address":    r'\b4[0-9AB][1-9A-HJ-NP-Za-km-z]{93}\b',
    # Ключи
    "WIF_Private_Key":   r'\b[5KL][1-9A-HJ-NP-Za-km-z]{50,51}\b',
    "Extended_xprv":     r'\bxprv[a-zA-Z0-9]{100,111}\b',
    "Extended_xpub":     r'\bxpub[a-zA-Z0-9]{100,111}\b',
    "Extended_zprv":     r'\bzprv[a-zA-Z0-9]{100,111}\b',
    "PEM_Private_Key":   r'-----BEGIN (?:EC |RSA |ENCRYPTED )?PRIVATE KEY-----',
    # Специфика кошельков
    "Keystore_UTC":      r'UTC--\d{4}-\d{2}-\d{2}T\d{2}',
    "Ethereum_Keystore": r'"crypto"\s*:\s*\{',
    "Derivation_Path":   r"m/\d+['/]\d+['/]\d+['/]?",
}

TARGET_FILENAMES = {
    "wallet.dat","wallet.json","wallet.txt","wallet.key","wallet.bak",
    "keystore","key.json","keys.json","private.key","private_key.txt",
    "seed.txt","seed.json","mnemonic.txt","recovery.txt","backup.txt",
    "bitcoin.conf","electrum.dat","electrum.json","electrum.wallet",
    "ethereum.json","eth_wallet.json","default_wallet","testnet_wallet",
    "passwords.txt","password.txt","pass.txt","creds.txt","credentials.txt",
    "secret.txt","secrets.txt","keys.txt","key.txt","crypto.txt",
    "btc.txt","eth.txt","xmr.txt","ltc.txt","doge.txt",
    ".bitcoin",".ethereum",".electrum",".monero",".litecoin",
    "keychain.txt","vault.txt","safe.txt","important.txt",
    "phrase.txt","words.txt","recovery_phrase.txt","seed_phrase.txt",
}

TARGET_PATTERNS = [
    r'wallet', r'keystore', r'private.*key', r'seed', r'mnemonic',
    r'bitcoin', r'ethereum', r'electrum', r'crypto', r'btc', r'eth.*wallet',
    r'UTC--\d{4}', r'backup.*key', r'key.*backup', r'secret',
    r'recovery', r'phrase', r'ledger', r'trezor', r'exodus',
]

TEXT_EXTENSIONS = {
    '.txt','.log','.csv','.json','.xml','.ini','.cfg','.conf',
    '.dat','.key','.pem','.asc','.gpg','.wallet','.bak',
    '.md','.rst','.html','.htm','.py','.js','.ts','.sql',
    '.env','.properties','.yaml','.yml','.toml','.sh','.bat',
    '.ps1','.vbs','.reg','.inf','.nfo','.rtf','.tex','',
}

SKIP_DIRS = {
    "windows","winnt","system32","syswow64","winsxs","$recycle.bin",
    "system volume information","recovery","perflogs","windows\\installer",
    "windows\\assembly","windows\\microsoft.net","node_modules",
    "__pycache__",".git","programdata\\microsoft\\windows",
    "windows\\softwaredistribution","windows\\temp",
}

# ─── Движок сканирования ──────────────────────────────────────────────────────
class ScanEngine:
    # Интервал между файлами — не даём CPU загрузиться на 100%
    THROTTLE_EVERY = 50    # каждые N файлов делаем микро-паузу
    THROTTLE_SLEEP = 0.005 # 5 мс — почти незаметно, но CPU дышит

    def __init__(self, config, log_queue, result_queue):
        self.config = config
        self.log_q  = log_queue
        self.res_q  = result_queue
        self.stop_flag  = threading.Event()
        self.pause_flag = threading.Event()
        self.stats = {"files": 0, "dirs": 0, "errors": 0, "found": 0, "skipped": 0}
        self.results = []
        self.bip39_set = set(BIP39_WORDLIST)
        self.max_size  = config.get("max_file_size_mb", 50) * 1024 * 1024

        # Компилируем все ключевые слова в один regex — O(n) вместо O(n*m)
        all_kw = list(set(CRYPTO_KEYWORDS + config.get("extra_keywords", [])))
        all_kw.sort(key=len, reverse=True)

        # Короткие слова (< 5 символов без пробелов) — только целые слова через \b
        # Длинные и фразы — ищем как подстроку (они и так специфичны)
        SHORT_STANDALONE = {
            "btc","eth","xrp","bnb","ada","dot","uni","bat","zrx","omg",
            "lrc","enj","trx","xlm","xmr","ltc","bch","bsv","zec","dcr",
            "vet","fil","one","ftm","ksm","xem","xym","xno","dai","ust",
            "mkr","snx","crv","yfi","sushi","aave","comp","gala","axs",
            "ilv","sand","mana","link","near","atom","algo","hbar","icp",
            "egld","avax","sol","luna","ftx","okex","seed","key","wif",
            "sид","эфир","биток",
        }

        parts = []
        for kw in all_kw:
            esc = re.escape(kw)
            # Фраза с пробелом или длинное слово — без \b (специфичны сами по себе)
            if " " in kw or len(kw) >= 6:
                parts.append(esc)
            # Короткое слово из списка — только целое слово
            elif kw.lower() in SHORT_STANDALONE:
                parts.append(r'\b' + esc + r'\b')
            # Остальные короткие — пропускаем (слишком много ложных срабатываний)
            # else: skip

        self.kw_regex = re.compile(
            "(" + "|".join(parts) + ")", re.IGNORECASE
        )

        # Компилируем regex паттерны заранее
        self.compiled_patterns = {
            name: re.compile(pat) for name, pat in REGEX_PATTERNS.items()
        }

        self.all_extensions = TEXT_EXTENSIONS | set(config.get("extra_extensions", []))

        # Компилируем паттерны имён файлов
        self.compiled_fname_patterns = [
            re.compile(p, re.IGNORECASE) for p in TARGET_PATTERNS
        ]

    def log(self, msg, level="INFO"):
        # Не блокируем если очередь переполнена — просто пропускаем лог
        try:
            self.log_q.put_nowait({
                "level": level, "msg": msg,
                "time": datetime.datetime.now().strftime("%H:%M:%S")
            })
        except queue.Full:
            pass

    def add_result(self, category, path, detail="", line_num=None, snippet=""):
        entry = {
            "category": category, "path": str(path), "detail": detail,
            "line": line_num, "snippet": snippet[:200] if snippet else "",
            "time": datetime.datetime.now().strftime("%H:%M:%S"),
        }
        self.results.append(entry)
        self.stats["found"] += 1
        # Результат в очередь — не блокируем
        try:
            self.res_q.put_nowait(entry)
        except queue.Full:
            pass

    def should_skip(self, path_str):
        if not self.config.get("skip_system_dirs", True):
            return False
        lower = path_str.lower().replace("/", "\\")
        return any(s in lower for s in SKIP_DIRS)

    def get_drives(self):
        forced = self.config.get("scan_drives", [])
        if forced:
            return [d if d.endswith("\\") else d + "\\" for d in forced]
        drives = []
        bitmask = ctypes.windll.kernel32.GetLogicalDrives()
        for letter in string.ascii_uppercase:
            if bitmask & 1:
                drives.append(f"{letter}:\\")
            bitmask >>= 1
        return drives

    def check_filename(self, fp):
        name = fp.name.lower()
        if name in TARGET_FILENAMES:
            self.add_result("Целевой файл", fp, f"Имя: {fp.name}")
            return True
        for pat in self.compiled_fname_patterns:
            if pat.search(name):
                self.add_result("Файл (паттерн)", fp, f"Паттерн: {pat.pattern}")
                return True
        return False

    # Строки которые точно не содержат реальных крипто-данных
    _JUNK_URL_RE    = re.compile(r'https?://', re.IGNORECASE)
    _JUNK_IMPORT_RE = re.compile(r'^\s*(import|from|require|use |#include)', re.IGNORECASE)
    _JUNK_COMMENT_RE= re.compile(r'^\s*[/#*;]')

    def _is_junk_line(self, line: str, kw: str) -> bool:
        """Возвращает True если строка — мусор (URL, импорт, комментарий с упоминанием монеты)"""
        if not line:
            return True
        # URL с упоминанием монеты (картинки, ссылки на сайты)
        if self._JUNK_URL_RE.search(line):
            return True
        # Строка импорта/require
        if self._JUNK_IMPORT_RE.match(line):
            return True
        # Комментарий
        if self._JUNK_COMMENT_RE.match(line):
            return True
        # Строка выглядит как путь к файлу с названием монеты
        if line.strip().startswith(("/", "\\", "C:", "D:")) and kw in line.lower():
            return True
        # JSON/YAML строка где ключевое слово — просто имя поля или значение в массиве зависимостей
        # напр: "chainlink": "^1.2.3" или "dependencies": { "chainlink": ...
        stripped = line.strip()
        if re.match(r'^["\']?' + re.escape(kw) + r'["\']?\s*[:\[]', stripped, re.IGNORECASE):
            return True
        # package.json зависимость: "@chainlink/contracts": "..."
        if re.match(r'^["\']?[@\w/-]*' + re.escape(kw) + r'["\']?\s*:', stripped, re.IGNORECASE):
            if re.search(r'["\'][\^~]?\d+\.\d+', stripped):  # версия semver
                return True
        return False

    def scan_content(self, fp):
        try:
            size = fp.stat().st_size
            if size == 0 or size > self.max_size:
                self.stats["skipped"] += 1
                return

            # Читаем как байты — быстрее чем text mode с кодировкой
            raw = fp.read_bytes()

            # Быстрая проверка: есть ли вообще что-то интересное до декодирования
            raw_lower = raw.lower()
            # Проверяем несколько самых важных байтовых маркеров
            quick_markers = [b"bitcoin", b"wallet", b"seed", b"private", b"mnemonic",
                             b"ethereum", b"electrum", b"xprv", b"-----begin",
                             b"\xd0\xbf\xd1\x80\xd0\xb8\xd0\xb2"]  # "прив" в utf-8
            if not any(m in raw_lower for m in quick_markers):
                # Нет маркеров — пропускаем дорогое декодирование
                return

            # Декодируем только если нашли маркер
            content = None
            for enc in ("utf-8", "cp1251", "latin-1"):
                try:
                    content = raw.decode(enc, errors="ignore")
                    break
                except Exception:
                    continue
            if not content:
                return

            content_lower = content.lower()
            lines = content.splitlines()
            ext = fp.suffix.lower()

            # Расширения которые почти никогда не содержат реальных ключей
            # — сканируем только по regex, не по ключевым словам
            CODE_EXTENSIONS = {'.py','.js','.ts','.jsx','.tsx','.rs','.go',
                               '.java','.cpp','.c','.h','.cs','.html','.htm',
                               '.css','.scss','.vue','.php','.rb','.sh','.bat',
                               '.ps1','.sql','.md','.rst','.xml','.toml','.lock'}

            is_code = ext in CODE_EXTENSIONS

            # ── Ключевые слова (только для не-кода) ──────────────────────
            if not is_code:
                found_kw_lines = {}
                for m in self.kw_regex.finditer(content_lower):
                    kw = m.group(0).lower()
                    if kw in found_kw_lines:
                        continue
                    ln = content_lower[:m.start()].count("\n") + 1
                    line_text = lines[ln - 1].strip() if ln <= len(lines) else ""

                    # Фильтр контекста — пропускаем мусорные строки
                    if self._is_junk_line(line_text, kw):
                        continue

                    if len(line_text) > 300:
                        line_text = line_text[:200] + "…"
                    found_kw_lines[kw] = (ln, line_text)

                for kw, (ln, line_text) in found_kw_lines.items():
                    self.add_result("Ключевое слово", fp, f"'{kw}'", ln, line_text)

            # ── Regex паттерны (для всех файлов) ─────────────────────────
            regex_patterns = [
                "Bitcoin_Legacy", "Bitcoin_Bech32", "Ethereum_Address",
                "WIF_Private_Key", "Extended_xprv", "Extended_xpub",
                "PEM_Private_Key", "Keystore_UTC", "Derivation_Path",
                "Monero_Address", "Ethereum_Keystore",
            ]
            for pname in regex_patterns:
                pat = self.compiled_patterns.get(pname)
                if not pat:
                    continue
                try:
                    m = pat.search(content)
                    if m:
                        ln = content[:m.start()].count("\n") + 1
                        raw_val = m.group(0)
                        masked = raw_val[:8] + "…" + raw_val[-4:] if len(raw_val) > 14 else raw_val
                        self.add_result(f"Regex:{pname}", fp, pname, ln, masked)
                except Exception:
                    pass

            # ── BIP39 seed detection ──────────────────────────────────────
            # Только маленькие файлы (< 100 KB) и не код
            # Порог высокий: нужно 18+ уникальных BIP39 слов
            # И соотношение BIP39/всего должно быть высоким (файл состоит из этих слов)
            if not is_code and size < 100 * 1024:
                all_words = re.findall(r'\b[a-z]{3,8}\b', content_lower)
                if all_words:
                    unique_words = set(all_words)
                    hits = unique_words & self.bip39_set
                    total_unique = len(unique_words)
                    ratio = len(hits) / total_unique if total_unique > 0 else 0
                    # Нужно: 18+ BIP39 слов И больше 40% слов файла из BIP39
                    if len(hits) >= 18 and ratio >= 0.40:
                        self.add_result(
                            "Возможная Seed-фраза", fp,
                            f"{len(hits)} BIP39 слов ({ratio:.0%} от уникальных)",
                            snippet=", ".join(sorted(hits)[:15])
                        )

        except PermissionError:
            pass
        except Exception:
            self.stats["errors"] += 1

    def scan_dir(self, root):
        try:
            for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
                if self.stop_flag.is_set():
                    return
                while self.pause_flag.is_set():
                    time.sleep(0.3)

                self.stats["dirs"] += 1
                dirnames[:] = [
                    d for d in dirnames
                    if not self.should_skip(os.path.join(dirpath, d))
                ]

                for fname in filenames:
                    if self.stop_flag.is_set():
                        return

                    fp = Path(dirpath) / fname
                    self.stats["files"] += 1

                    try:
                        self.check_filename(fp)
                        if fp.suffix.lower() in self.all_extensions:
                            self.scan_content(fp)
                    except PermissionError:
                        pass
                    except Exception:
                        self.stats["errors"] += 1

                    # Троттлинг — каждые N файлов отдаём CPU
                    if self.stats["files"] % self.THROTTLE_EVERY == 0:
                        time.sleep(self.THROTTLE_SLEEP)

                    # Статистика в лог каждые 2000 файлов
                    if self.stats["files"] % 2000 == 0:
                        self.log(
                            f"Файлов: {self.stats['files']:,}  "
                            f"Папок: {self.stats['dirs']:,}  "
                            f"Найдено: {self.stats['found']}",
                            "STAT"
                        )
        except PermissionError:
            self.log(f"Нет доступа: {root}", "WARN")
        except Exception as e:
            self.log(f"Ошибка: {root} — {e}", "ERROR")
            self.stats["errors"] += 1

    def run(self):
        self.log("═" * 55, "SEP")
        self.log("  CRYPTO SCANNER v2.0  —  Запуск сканирования", "TITLE")
        self.log("═" * 55, "SEP")

        drives = self.get_drives()
        self.log(f"Диски: {', '.join(drives)}", "INFO")

        # Приоритетные пути
        priority = self.config.get("priority_paths", []) + self.config.get("custom_paths", [])
        if priority:
            self.log("── Приоритетное сканирование ──", "SEP")
            for drive in drives:
                users = os.path.join(drive, "Users")
                docs  = os.path.join(drive, "Documents and Settings")
                bases = []
                if os.path.exists(users):
                    try:
                        bases += [os.path.join(users, u) for u in os.listdir(users)
                                  if os.path.isdir(os.path.join(users, u))]
                    except Exception:
                        pass
                if os.path.exists(docs):
                    try:
                        bases += [os.path.join(docs, u) for u in os.listdir(docs)
                                  if os.path.isdir(os.path.join(docs, u))]
                    except Exception:
                        pass
                for base in bases:
                    for rel in priority:
                        full = os.path.join(base, rel)
                        if os.path.exists(full):
                            self.log(f"★ Приоритет: {full}", "PRIO")
                            self.scan_dir(full)
                # Абсолютные пути
                for rel in priority:
                    if os.path.isabs(rel) and os.path.exists(rel):
                        self.log(f"★ Абсолютный: {rel}", "PRIO")
                        self.scan_dir(rel)

        # Полное сканирование
        self.log("── Полное сканирование дисков ──", "SEP")
        for drive in drives:
            if self.stop_flag.is_set():
                break
            self.log(f"Диск: {drive}", "INFO")
            self.scan_dir(drive)

        self.log("═" * 55, "SEP")
        self.log(
            f"ГОТОВО  Файлов: {self.stats['files']:,}  "
            f"Найдено: {self.stats['found']}  "
            f"Ошибок: {self.stats['errors']}",
            "DONE"
        )
        self.log_q.put({"level": "DONE_SIGNAL"})

    def save_report(self, out_dir):
        ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        os.makedirs(out_dir, exist_ok=True)

        json_path = os.path.join(out_dir, f"crypto_scan_{ts}.json")
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump({"stats": self.stats, "results": self.results}, f,
                      ensure_ascii=False, indent=2)

        txt_path = os.path.join(out_dir, f"crypto_scan_{ts}.txt")
        with open(txt_path, "w", encoding="utf-8") as f:
            f.write(f"CRYPTO SCANNER v2.0 — Отчёт\n")
            f.write(f"Дата: {ts}\n{'='*60}\n\n")
            f.write(f"Файлов просканировано: {self.stats['files']:,}\n")
            f.write(f"Папок просканировано:  {self.stats['dirs']:,}\n")
            f.write(f"Найдено совпадений:    {self.stats['found']}\n")
            f.write(f"Ошибок доступа:        {self.stats['errors']}\n\n")
            f.write("="*60 + "\n\nРЕЗУЛЬТАТЫ:\n\n")
            by_cat = {}
            for r in self.results:
                by_cat.setdefault(r["category"], []).append(r)
            for cat, items in sorted(by_cat.items()):
                f.write(f"\n[{cat}] — {len(items)} совпадений\n{'-'*50}\n")
                for it in items:
                    loc = f":{it['line']}" if it["line"] else ""
                    f.write(f"  {it['path']}{loc}\n")
                    f.write(f"  → {it['detail']}\n")
                    if it["snippet"]:
                        f.write(f"  ↳ {it['snippet']}\n")
                    f.write("\n")
        return txt_path, json_path

# ─── Утилиты GUI ─────────────────────────────────────────────────────────────
def load_config():
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                cfg = json.load(f)
            # merge with defaults
            for k, v in DEFAULT_CONFIG.items():
                cfg.setdefault(k, v)
            return cfg
        except Exception:
            pass
    return dict(DEFAULT_CONFIG)

def save_config(cfg):
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(cfg, f, ensure_ascii=False, indent=2)

# ─── Главное окно ─────────────────────────────────────────────────────────────
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.config_data = load_config()
        self.T = THEMES[self.config_data.get("theme", "Dark Hacker")]
        self.title("CryptoScanner v2.0")
        self.geometry("1100x720")
        self.minsize(900, 600)
        self.configure(bg=self.T["bg"])
        self._apply_ttk_style()
        self.log_queue    = queue.Queue(maxsize=500)
        self.result_queue = queue.Queue(maxsize=2000)
        self.engine       = None
        self.scan_thread  = None
        self.scan_running = False
        self.all_results  = []
        self._build_ui()
        self._poll()

    # ── TTK стиль ──────────────────────────────────────────────────────────
    def _apply_ttk_style(self):
        T = self.T
        s = ttk.Style(self)
        s.theme_use("clam")
        s.configure(".",
            background=T["bg"], foreground=T["text"],
            fieldbackground=T["bg2"], bordercolor=T["border"],
            troughcolor=T["bg3"], selectbackground=T["accent3"],
            selectforeground=T["text"], font=T["font_main"])
        s.configure("TFrame",  background=T["bg"])
        s.configure("TLabel",  background=T["bg"],  foreground=T["text"])
        s.configure("TEntry",  fieldbackground=T["bg2"], foreground=T["text"],
                    insertcolor=T["accent"], bordercolor=T["border"])
        s.configure("TNotebook", background=T["bg"], bordercolor=T["border"])
        s.configure("TNotebook.Tab",
            background=T["bg3"], foreground=T["text2"],
            padding=[12, 4], bordercolor=T["border"])
        s.map("TNotebook.Tab",
            background=[("selected", T["bg2"])],
            foreground=[("selected", T["accent"])])
        s.configure("Treeview",
            background=T["bg2"], foreground=T["text2"],
            fieldbackground=T["bg2"], bordercolor=T["border"],
            rowheight=22, font=T["font_mono"])
        s.configure("Treeview.Heading",
            background=T["bg3"], foreground=T["accent"],
            bordercolor=T["border"], font=T["font_main"])
        s.map("Treeview", background=[("selected", T["accent3"])],
              foreground=[("selected", T["accent"])])
        s.configure("Vertical.TScrollbar",
            background=T["bg3"], troughcolor=T["bg"],
            arrowcolor=T["accent"], bordercolor=T["border"])
        s.configure("Horizontal.TScrollbar",
            background=T["bg3"], troughcolor=T["bg"],
            arrowcolor=T["accent"], bordercolor=T["border"])
        s.configure("TCheckbutton",
            background=T["bg"], foreground=T["text2"],
            indicatorcolor=T["bg2"], indicatorrelief="flat")
        s.map("TCheckbutton", indicatorcolor=[("selected", T["accent"])])
        s.configure("TCombobox",
            fieldbackground=T["bg2"], foreground=T["text"],
            selectbackground=T["accent3"], arrowcolor=T["accent"])
        s.configure("TProgressbar",
            troughcolor=T["bg3"], background=T["accent"],
            bordercolor=T["border"])

    # ── Построение UI ──────────────────────────────────────────────────────
    def _build_ui(self):
        T = self.T
        # Заголовок
        hdr = tk.Frame(self, bg=T["bg2"], height=52)
        hdr.pack(fill="x")
        hdr.pack_propagate(False)
        tk.Label(hdr, text="⬡  CRYPTO SCANNER", font=T["font_title"],
                 bg=T["bg2"], fg=T["accent"]).pack(side="left", padx=18, pady=10)
        tk.Label(hdr, text="v2.0", font=(T["font_main"][0], 9),
                 bg=T["bg2"], fg=T["text_dim"]).pack(side="left", pady=14)
        # Тема (справа в хедере)
        tk.Label(hdr, text="Тема:", bg=T["bg2"], fg=T["text_dim"],
                 font=T["font_main"]).pack(side="right", padx=(0,8))
        self.theme_var = tk.StringVar(value=self.config_data.get("theme","Dark Hacker"))
        cb = ttk.Combobox(hdr, textvariable=self.theme_var,
                          values=list(THEMES.keys()), width=14, state="readonly")
        cb.pack(side="right", padx=(0,4), pady=10)
        cb.bind("<<ComboboxSelected>>", self._change_theme)

        # Notebook (вкладки)
        self.nb = ttk.Notebook(self)
        self.nb.pack(fill="both", expand=True, padx=6, pady=(4,0))

        self.tab_scan     = ttk.Frame(self.nb)
        self.tab_results  = ttk.Frame(self.nb)
        self.tab_settings = ttk.Frame(self.nb)
        self.nb.add(self.tab_scan,     text="  ▶  Сканирование  ")
        self.nb.add(self.tab_results,  text="  ◈  Результаты  ")
        self.nb.add(self.tab_settings, text="  ⚙  Настройки  ")

        self._build_scan_tab()
        self._build_results_tab()
        self._build_settings_tab()

        # Статус-бар
        sb = tk.Frame(self, bg=T["bg3"], height=24)
        sb.pack(fill="x", side="bottom")
        sb.pack_propagate(False)
        self.status_var = tk.StringVar(value="Готов к сканированию")
        tk.Label(sb, textvariable=self.status_var, bg=T["bg3"],
                 fg=T["text_dim"], font=(T["font_main"][0], 8),
                 anchor="w").pack(side="left", padx=8)
        self.stat_var = tk.StringVar(value="")
        tk.Label(sb, textvariable=self.stat_var, bg=T["bg3"],
                 fg=T["accent2"], font=(T["font_main"][0], 8),
                 anchor="e").pack(side="right", padx=8)

    # ── Вкладка Сканирование ───────────────────────────────────────────────
    def _build_scan_tab(self):
        T = self.T
        p = self.tab_scan

        # Панель кнопок
        btn_frame = tk.Frame(p, bg=T["bg2"], pady=8)
        btn_frame.pack(fill="x", padx=6, pady=(6,0))

        self.btn_start = self._btn(btn_frame, "▶  СТАРТ", self._start_scan,
                                   T["accent"], T["bg"])
        self.btn_start.pack(side="left", padx=(8,4))

        self.btn_pause = self._btn(btn_frame, "⏸  ПАУЗА", self._pause_scan,
                                   T["warn"], T["bg"])
        self.btn_pause.pack(side="left", padx=4)
        self.btn_pause.config(state="disabled")

        self.btn_stop = self._btn(btn_frame, "■  СТОП", self._stop_scan,
                                  T["danger"], T["bg"])
        self.btn_stop.pack(side="left", padx=4)
        self.btn_stop.config(state="disabled")

        self.btn_save = self._btn(btn_frame, "💾  СОХРАНИТЬ ОТЧЁТ", self._save_report,
                                  T["accent2"], T["bg"])
        self.btn_save.pack(side="left", padx=4)
        self.btn_save.config(state="disabled")

        self.btn_clear = self._btn(btn_frame, "🗑  ОЧИСТИТЬ", self._clear_log,
                                   T["text_dim"], T["bg"])
        self.btn_clear.pack(side="right", padx=8)

        # Прогресс
        prog_frame = tk.Frame(p, bg=T["bg"])
        prog_frame.pack(fill="x", padx=6, pady=4)
        self.progress = ttk.Progressbar(prog_frame, mode="indeterminate", length=200)
        self.progress.pack(side="left", fill="x", expand=True)
        self.found_label = tk.Label(prog_frame, text="Найдено: 0",
                                    bg=T["bg"], fg=T["found"],
                                    font=(T["font_main"][0], 10, "bold"))
        self.found_label.pack(side="right", padx=8)

        # Лог
        log_frame = tk.Frame(p, bg=T["bg"])
        log_frame.pack(fill="both", expand=True, padx=6, pady=(0,6))

        self.log_text = tk.Text(
            log_frame, bg=T["bg2"], fg=T["text2"],
            font=T["font_mono"], wrap="none",
            insertbackground=T["accent"],
            selectbackground=T["accent3"],
            relief="flat", bd=0, state="disabled",
            highlightthickness=1, highlightbackground=T["border"]
        )
        vsb = ttk.Scrollbar(log_frame, orient="vertical",   command=self.log_text.yview)
        hsb = ttk.Scrollbar(log_frame, orient="horizontal",  command=self.log_text.xview)
        self.log_text.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        vsb.pack(side="right",  fill="y")
        hsb.pack(side="bottom", fill="x")
        self.log_text.pack(fill="both", expand=True)

        # Теги цветов лога
        self.log_text.tag_configure("INFO",  foreground=T["text2"])
        self.log_text.tag_configure("FOUND", foreground=T["found"])
        self.log_text.tag_configure("WARN",  foreground=T["warn"])
        self.log_text.tag_configure("ERROR", foreground=T["danger"])
        self.log_text.tag_configure("SEP",   foreground=T["text_dim"])
        self.log_text.tag_configure("PRIO",  foreground=T["accent"])
        self.log_text.tag_configure("STAT",  foreground=T["accent2"])
        self.log_text.tag_configure("TITLE", foreground=T["accent"],
                                    font=(T["font_mono"][0], T["font_mono"][1], "bold"))
        self.log_text.tag_configure("DONE",  foreground=T["accent"],
                                    font=(T["font_mono"][0], T["font_mono"][1], "bold"))

    # ── Вкладка Результаты ─────────────────────────────────────────────────
    def _build_results_tab(self):
        T = self.T
        p = self.tab_results

        # Фильтр
        flt = tk.Frame(p, bg=T["bg2"], pady=6)
        flt.pack(fill="x", padx=6, pady=(6,0))
        tk.Label(flt, text="Фильтр:", bg=T["bg2"], fg=T["text_dim"],
                 font=T["font_main"]).pack(side="left", padx=(8,4))
        self.filter_var = tk.StringVar()
        self.filter_var.trace_add("write", lambda *_: self._apply_filter())
        fe = ttk.Entry(flt, textvariable=self.filter_var, width=30)
        fe.pack(side="left", padx=4)

        tk.Label(flt, text="Категория:", bg=T["bg2"], fg=T["text_dim"],
                 font=T["font_main"]).pack(side="left", padx=(12,4))
        self.cat_var = tk.StringVar(value="Все")
        self.cat_cb  = ttk.Combobox(flt, textvariable=self.cat_var,
                                    values=["Все"], width=22, state="readonly")
        self.cat_cb.pack(side="left", padx=4)
        self.cat_cb.bind("<<ComboboxSelected>>", lambda *_: self._apply_filter())

        self.res_count = tk.Label(flt, text="0 записей", bg=T["bg2"],
                                  fg=T["accent2"], font=T["font_main"])
        self.res_count.pack(side="right", padx=8)

        # Таблица
        tree_frame = tk.Frame(p, bg=T["bg"])
        tree_frame.pack(fill="both", expand=True, padx=6, pady=4)

        cols = ("category","path","detail","line","time")
        self.tree = ttk.Treeview(tree_frame, columns=cols, show="headings",
                                 selectmode="browse")
        self.tree.heading("category", text="Категория")
        self.tree.heading("path",     text="Путь к файлу")
        self.tree.heading("detail",   text="Деталь")
        self.tree.heading("line",     text="Строка")
        self.tree.heading("time",     text="Время")
        self.tree.column("category", width=160, minwidth=100)
        self.tree.column("path",     width=380, minwidth=200)
        self.tree.column("detail",   width=200, minwidth=100)
        self.tree.column("line",     width=60,  minwidth=40)
        self.tree.column("time",     width=70,  minwidth=60)

        vsb2 = ttk.Scrollbar(tree_frame, orient="vertical",   command=self.tree.yview)
        hsb2 = ttk.Scrollbar(tree_frame, orient="horizontal",  command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb2.set, xscrollcommand=hsb2.set)
        vsb2.pack(side="right",  fill="y")
        hsb2.pack(side="bottom", fill="x")
        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<Double-1>", self._open_file)
        self.tree.bind("<Button-3>", self._tree_context_menu)

        # Превью
        prev_frame = tk.Frame(p, bg=T["bg"], height=90)
        prev_frame.pack(fill="x", padx=6, pady=(0,6))
        prev_frame.pack_propagate(False)
        tk.Label(prev_frame, text="Фрагмент:", bg=T["bg"],
                 fg=T["text_dim"], font=T["font_main"]).pack(anchor="w", padx=4)
        self.snippet_var = tk.StringVar()
        tk.Label(prev_frame, textvariable=self.snippet_var,
                 bg=T["bg2"], fg=T["found"], font=T["font_mono"],
                 anchor="w", wraplength=900, justify="left",
                 relief="flat", bd=0,
                 highlightthickness=1, highlightbackground=T["border"]
                 ).pack(fill="both", expand=True, padx=4, pady=2)
        self.tree.bind("<<TreeviewSelect>>", self._show_snippet)

    # ── Вкладка Настройки ─────────────────────────────────────────────────
    def _build_settings_tab(self):
        T = self.T
        p = self.tab_settings

        canvas = tk.Canvas(p, bg=T["bg"], highlightthickness=0)
        vsb = ttk.Scrollbar(p, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=vsb.set)
        vsb.pack(side="right", fill="y")
        canvas.pack(fill="both", expand=True)
        inner = tk.Frame(canvas, bg=T["bg"])
        win_id = canvas.create_window((0,0), window=inner, anchor="nw")
        inner.bind("<Configure>", lambda e: canvas.configure(
            scrollregion=canvas.bbox("all")))
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(win_id, width=e.width))

        def section(parent, title):
            tk.Label(parent, text=f"  {title}", bg=T["bg3"], fg=T["accent"],
                     font=(T["font_main"][0], 10, "bold"),
                     anchor="w").pack(fill="x", pady=(12,2), padx=6)
            f = tk.Frame(parent, bg=T["bg2"],
                         highlightthickness=1, highlightbackground=T["border"])
            f.pack(fill="x", padx=6, pady=(0,4))
            return f

        def row(parent, label, widget_fn):
            r = tk.Frame(parent, bg=T["bg2"])
            r.pack(fill="x", padx=8, pady=3)
            tk.Label(r, text=label, bg=T["bg2"], fg=T["text2"],
                     font=T["font_main"], width=26, anchor="w").pack(side="left")
            widget_fn(r)

        # ── Общие ──
        f1 = section(inner, "Общие параметры")
        self.v_hidden = tk.BooleanVar(value=self.config_data.get("scan_hidden", True))
        row(f1, "Сканировать скрытые файлы",
            lambda r: ttk.Checkbutton(r, variable=self.v_hidden).pack(side="left"))

        self.v_skip_sys = tk.BooleanVar(value=self.config_data.get("skip_system_dirs", True))
        row(f1, "Пропускать системные папки",
            lambda r: ttk.Checkbutton(r, variable=self.v_skip_sys).pack(side="left"))

        self.v_maxsize = tk.StringVar(value=str(self.config_data.get("max_file_size_mb", 50)))
        row(f1, "Макс. размер файла (МБ)",
            lambda r: ttk.Entry(r, textvariable=self.v_maxsize, width=8).pack(side="left"))

        # ── Диски ──
        f2 = section(inner, "Диски для сканирования (пусто = все)")
        self.v_drives = tk.StringVar(
            value=", ".join(self.config_data.get("scan_drives", [])))
        row(f2, "Диски (напр. C:, D:)",
            lambda r: ttk.Entry(r, textvariable=self.v_drives, width=30).pack(side="left"))

        # ── Приоритетные пути ──
        f3 = section(inner, "Приоритетные пути (относительные или абсолютные)")
        tk.Label(f3, text="  Один путь на строку. Относительные пути ищутся в папках пользователей.",
                 bg=T["bg2"], fg=T["text_dim"], font=(T["font_main"][0], 8),
                 anchor="w").pack(fill="x", padx=8)
        self.prio_text = tk.Text(f3, bg=T["bg"], fg=T["text2"],
                                 font=T["font_mono"], height=10,
                                 insertbackground=T["accent"],
                                 relief="flat", bd=0,
                                 highlightthickness=1, highlightbackground=T["border"])
        self.prio_text.pack(fill="x", padx=8, pady=4)
        self.prio_text.insert("1.0", "\n".join(self.config_data.get("priority_paths", [])))

        # ── Доп. пути ──
        f4 = section(inner, "Дополнительные пути для сканирования")
        self.custom_text = tk.Text(f4, bg=T["bg"], fg=T["text2"],
                                   font=T["font_mono"], height=4,
                                   insertbackground=T["accent"],
                                   relief="flat", bd=0,
                                   highlightthickness=1, highlightbackground=T["border"])
        self.custom_text.pack(fill="x", padx=8, pady=4)
        self.custom_text.insert("1.0", "\n".join(self.config_data.get("custom_paths", [])))
        self._btn(f4, "  + Добавить папку", self._browse_custom,
                  T["accent3"], T["accent"]).pack(anchor="w", padx=8, pady=4)

        # ── Доп. ключевые слова ──
        f5 = section(inner, "Дополнительные ключевые слова")
        self.kw_text = tk.Text(f5, bg=T["bg"], fg=T["text2"],
                               font=T["font_mono"], height=4,
                               insertbackground=T["accent"],
                               relief="flat", bd=0,
                               highlightthickness=1, highlightbackground=T["border"])
        self.kw_text.pack(fill="x", padx=8, pady=4)
        self.kw_text.insert("1.0", "\n".join(self.config_data.get("extra_keywords", [])))

        # ── Папка вывода ──
        f6 = section(inner, "Папка для сохранения отчётов")
        out_row = tk.Frame(f6, bg=T["bg2"])
        out_row.pack(fill="x", padx=8, pady=4)
        self.v_outdir = tk.StringVar(value=self.config_data.get("output_dir", ""))
        ttk.Entry(out_row, textvariable=self.v_outdir, width=50).pack(side="left", padx=(0,4))
        self._btn(out_row, "Обзор", self._browse_outdir,
                  T["btn"], T["accent"]).pack(side="left")

        # Кнопка сохранить настройки
        self._btn(inner, "  💾  СОХРАНИТЬ НАСТРОЙКИ  ", self._save_settings,
                  T["accent"], T["bg"]).pack(pady=12)

    # ── Вспомогательные методы ─────────────────────────────────────────────
    def _btn(self, parent, text, cmd, bg, fg):
        b = tk.Button(parent, text=text, command=cmd,
                      bg=bg, fg=fg, activebackground=self.T["btn_hover"],
                      activeforeground=self.T["accent"],
                      font=self.T["font_main"], relief="flat",
                      bd=0, padx=10, pady=4, cursor="hand2")
        return b

    def _write_log(self, msg, level="INFO"):
        self.log_text.config(state="normal")
        ts_msg = f"[{datetime.datetime.now().strftime('%H:%M:%S')}] {msg}\n"
        self.log_text.insert("end", ts_msg, level)
        self.log_text.see("end")
        self.log_text.config(state="disabled")

    def _poll(self):
        # Лог — максимум 20 сообщений за тик чтобы GUI не замерзал
        try:
            for _ in range(20):
                item = self.log_queue.get_nowait()
                if item.get("level") == "DONE_SIGNAL":
                    self._on_scan_done()
                    break
                self._write_log(item["msg"], item.get("level", "INFO"))
                if item.get("level") == "STAT" and self.engine:
                    s = self.engine.stats
                    self.stat_var.set(
                        f"Файлов: {s['files']:,}  Папок: {s['dirs']:,}  "
                        f"Найдено: {s['found']}  Ошибок: {s['errors']}")
        except queue.Empty:
            pass

        # Результаты — максимум 30 за тик, батчевая вставка в дерево
        new_results = []
        try:
            for _ in range(30):
                new_results.append(self.result_queue.get_nowait())
        except queue.Empty:
            pass

        if new_results:
            for r in new_results:
                self.all_results.append(r)
                self.tree.insert("", "end", values=(
                    r["category"], r["path"], r["detail"],
                    r["line"] or "", r["time"]
                ))
            self.found_label.config(text=f"Найдено: {len(self.all_results)}")
            # Обновляем категории только если появились новые
            cats = ["Все"] + sorted({x["category"] for x in self.all_results})
            if list(self.cat_cb["values"]) != cats:
                self.cat_cb["values"] = cats

        self.after(200, self._poll)

    def _apply_filter(self):
        flt  = self.filter_var.get().lower()
        cat  = self.cat_var.get()
        self.tree.delete(*self.tree.get_children())
        count = 0
        for r in self.all_results:
            if cat != "Все" and r["category"] != cat:
                continue
            if flt and flt not in r["path"].lower() and flt not in r["detail"].lower():
                continue
            self.tree.insert("", "end", values=(
                r["category"], r["path"], r["detail"],
                r["line"] or "", r["time"]
            ))
            count += 1
        self.res_count.config(text=f"{count} записей")

    def _show_snippet(self, _=None):
        sel = self.tree.selection()
        if not sel:
            return
        vals = self.tree.item(sel[0], "values")
        path, line = vals[1], vals[3]
        for r in self.all_results:
            if r["path"] == path and str(r.get("line","")) == str(line):
                self.snippet_var.set(r.get("snippet",""))
                return

    def _open_file(self, _=None):
        sel = self.tree.selection()
        if not sel:
            return
        path = self.tree.item(sel[0], "values")[1]
        if os.path.exists(path):
            os.startfile(os.path.dirname(path))

    def _tree_context_menu(self, event):
        T = self.T
        item = self.tree.identify_row(event.y)
        if not item:
            return
        self.tree.selection_set(item)
        path = self.tree.item(item, "values")[1]
        menu = tk.Menu(self, tearoff=0, bg=T["bg2"], fg=T["text"],
                       activebackground=T["accent3"], activeforeground=T["accent"],
                       font=T["font_main"], bd=0)
        menu.add_command(label="Открыть папку",
                         command=lambda: os.startfile(os.path.dirname(path))
                         if os.path.exists(os.path.dirname(path)) else None)
        menu.add_command(label="Копировать путь",
                         command=lambda: (self.clipboard_clear(),
                                          self.clipboard_append(path)))
        menu.tk_popup(event.x_root, event.y_root)

    def _change_theme(self, _=None):
        name = self.theme_var.get()
        self.config_data["theme"] = name
        save_config(self.config_data)
        messagebox.showinfo("Тема", f"Тема «{name}» будет применена при следующем запуске.")

    def _browse_outdir(self):
        d = filedialog.askdirectory()
        if d:
            self.v_outdir.set(d)

    def _browse_custom(self):
        d = filedialog.askdirectory()
        if d:
            cur = self.custom_text.get("1.0","end").strip()
            self.custom_text.insert("end", ("\n" if cur else "") + d)

    def _save_settings(self):
        self.config_data["scan_hidden"]      = self.v_hidden.get()
        self.config_data["skip_system_dirs"] = self.v_skip_sys.get()
        self.config_data["output_dir"]       = self.v_outdir.get()
        try:
            self.config_data["max_file_size_mb"] = int(self.v_maxsize.get())
        except ValueError:
            pass
        drives_raw = self.v_drives.get().strip()
        self.config_data["scan_drives"] = (
            [d.strip() for d in drives_raw.split(",") if d.strip()]
            if drives_raw else []
        )
        self.config_data["priority_paths"] = [
            l for l in self.prio_text.get("1.0","end").splitlines() if l.strip()
        ]
        self.config_data["custom_paths"] = [
            l for l in self.custom_text.get("1.0","end").splitlines() if l.strip()
        ]
        self.config_data["extra_keywords"] = [
            l for l in self.kw_text.get("1.0","end").splitlines() if l.strip()
        ]
        save_config(self.config_data)
        messagebox.showinfo("Настройки", "Настройки сохранены.")

    def _clear_log(self):
        self.log_text.config(state="normal")
        self.log_text.delete("1.0","end")
        self.log_text.config(state="disabled")

    def _save_report(self):
        if not self.engine or not self.engine.results:
            messagebox.showwarning("Отчёт", "Нет данных для сохранения.")
            return
        out = self.config_data.get("output_dir") or os.path.dirname(os.path.abspath(__file__))
        txt, jsn = self.engine.save_report(out)
        messagebox.showinfo("Отчёт сохранён",
                            f"TXT: {txt}\nJSON: {jsn}")

    # ── Управление сканированием ───────────────────────────────────────────
    def _start_scan(self):
        if self.scan_running:
            return
        self.all_results.clear()
        self.tree.delete(*self.tree.get_children())
        self.cat_cb["values"] = ["Все"]
        self.cat_var.set("Все")
        self.found_label.config(text="Найдено: 0")
        self.log_queue    = queue.Queue(maxsize=500)
        self.result_queue = queue.Queue(maxsize=2000)

        self.engine = ScanEngine(self.config_data, self.log_queue, self.result_queue)
        self.scan_thread = threading.Thread(target=self.engine.run, daemon=True)
        self.scan_thread.start()
        self.scan_running = True

        self.btn_start.config(state="disabled")
        self.btn_pause.config(state="normal")
        self.btn_stop.config(state="normal")
        self.btn_save.config(state="disabled")
        self.progress.start(12)
        self.status_var.set("Сканирование...")
        self.nb.select(self.tab_scan)

    def _pause_scan(self):
        if not self.engine:
            return
        if self.engine.pause_flag.is_set():
            self.engine.pause_flag.clear()
            self.btn_pause.config(text="⏸  ПАУЗА")
            self.status_var.set("Сканирование...")
            self.progress.start(12)
        else:
            self.engine.pause_flag.set()
            self.btn_pause.config(text="▶  ПРОДОЛЖИТЬ")
            self.status_var.set("Пауза")
            self.progress.stop()

    def _stop_scan(self):
        if self.engine:
            self.engine.stop_flag.set()
            self.engine.pause_flag.clear()
        self.status_var.set("Остановлено")
        self._on_scan_done()

    def _on_scan_done(self):
        self.scan_running = False
        self.progress.stop()
        self.btn_start.config(state="normal")
        self.btn_pause.config(state="disabled", text="⏸  ПАУЗА")
        self.btn_stop.config(state="disabled")
        self.btn_save.config(state="normal")
        if self.engine:
            s = self.engine.stats
            self.status_var.set(
                f"Готово — файлов: {s['files']:,}, найдено: {s['found']}, ошибок: {s['errors']}")
            self.stat_var.set(
                f"Файлов: {s['files']:,}  Папок: {s['dirs']:,}  "
                f"Найдено: {s['found']}  Ошибок: {s['errors']}")
        # Авто-сохранение
        if self.engine and self.engine.results:
            out = self.config_data.get("output_dir") or os.path.dirname(os.path.abspath(__file__))
            try:
                txt, _ = self.engine.save_report(out)
                self._write_log(f"Отчёт автосохранён: {txt}", "DONE")
            except Exception as e:
                self._write_log(f"Ошибка автосохранения: {e}", "ERROR")
        self.nb.select(self.tab_results)


# ─── Точка входа ──────────────────────────────────────────────────────────────
if __name__ == "__main__":
    # ОБЯЗАТЕЛЬНО для PyInstaller — предотвращает рекурсивный запуск процессов
    multiprocessing.freeze_support()

    try:
        app = App()
        app.mainloop()
    except Exception as e:
        import traceback
        # Записываем ошибку в файл рядом с exe
        err_path = os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), "error.log")
        with open(err_path, "w", encoding="utf-8") as f:
            f.write(traceback.format_exc())
        # Показываем через tkinter если возможно, иначе через input
        try:
            import tkinter.messagebox as mb
            root = tk.Tk(); root.withdraw()
            mb.showerror("Ошибка запуска", f"{e}\n\nПодробности в файле:\n{err_path}")
            root.destroy()
        except Exception:
            print(f"\nОШИБКА: {e}")
            print(f"Лог: {err_path}")
            input("\nНажмите Enter для выхода...")
