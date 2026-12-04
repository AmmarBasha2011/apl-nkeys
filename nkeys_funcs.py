"""مولّد تلقائياً — مكتبة nkeys لـ APL.

مكتبة nkeys للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nkeys، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NKEYS_FUNCS = {
    "نكيس_ديكود_سيد": "nkeys.decode_seed",
    "نكيس_فاليد_بريفيكس_بيت": "nkeys.valid_prefix_byte",
    "نكيس_فاليد_بوبليك_بريفيكس_بيت": "nkeys.valid_public_prefix_byte",
    "نكيس_فروم_سيد": "nkeys.from_seed",
    "نكيس_كرك_16": "nkeys.crc16",
    "نكيس_كرك_16_تشيكسوم": "nkeys.crc16_checksum",
    "نكيس_مفتاح_زوج": "nkeys.KeyPair",
    "نكيس_مفتاح_زوج_سيجن": "nkeys.KeyPair.sign",
    "نكيس_مفتاح_زوج_فيريفي": "nkeys.KeyPair.verify",
    "نكيس_مفتاح_زوج_ويب": "nkeys.KeyPair.wipe",
    "نكيس_نكيس_خطأ": "nkeys.NkeysError",
    "نكيس_ير_بوبليك_مفتاح_فقط": "nkeys.ErrPublicKeyOnly",
    "نكيس_ير_كانوت_سيجن": "nkeys.ErrCannotSign",
    "نكيس_ير_ينفاليد_بريفيكس_بيت": "nkeys.ErrInvalidPrefixByte",
    "نكيس_ير_ينفاليد_بوبليك_مفتاح": "nkeys.ErrInvalidPublicKey",
    "نكيس_ير_ينفاليد_سيجناتور": "nkeys.ErrInvalidSignature",
    "نكيس_ير_ينفاليد_سيد": "nkeys.ErrInvalidSeed",
    "نكيس_ير_ينفاليد_سيد_طول": "nkeys.ErrInvalidSeedLen",
    "نكيس_ير_ينفاليد_مفتاح": "nkeys.ErrInvalidKey",
    "نكيس_ير_ينفاليد_ينكودينج": "nkeys.ErrInvalidEncoding",
    "نكيس_ينكود_سيد": "nkeys.encode_seed",
}

NKEYS_CONSTS = {
    "نكيس_بريفيكس_BYTE_SEED": "nkeys.PREFIX_BYTE_SEED",
    "نكيس_بريفيكس_BYTE_USER": "nkeys.PREFIX_BYTE_USER",
    "نكيس_بريفيكس_BYTE_اكاونت": "nkeys.PREFIX_BYTE_ACCOUNT",
    "نكيس_بريفيكس_BYTE_بريفات": "nkeys.PREFIX_BYTE_PRIVATE",
    "نكيس_بريفيكس_BYTE_سيرفير": "nkeys.PREFIX_BYTE_SERVER",
    "نكيس_بريفيكس_BYTE_كلوستير": "nkeys.PREFIX_BYTE_CLUSTER",
    "نكيس_بريفيكس_BYTE_وبيراتور": "nkeys.PREFIX_BYTE_OPERATOR",
}

IMPORT_MODULES = ['nkeys']
IMPORT_CHECK = r"(?<![\w.])(?:nkeys)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NKEYS_HELP = [
    "# nkeys - مكتبة nkeys للغة APL",
]

_NKEYS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nkeys_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NKEYS_CONSTS:
        return NKEYS_CONSTS[word]
    if word in NKEYS_FUNCS:
        return NKEYS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NKEYS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NKEYS_TOKEN.sub(_nkeys_replace, text)
