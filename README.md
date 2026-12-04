# مكتبة nkeys للغة APL

مكتبة nkeys للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `nkeys`.

## التثبيت

```
عمار مكتبة تحميل nkeys
```

أو من داخل مشروعك:

```apl
استورد nkeys
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `nkeys`، فلازم تكون متسطبة:

```
pip install nkeys
```

## الكلمات اللي بتضيفها

**28 عنصراً عربياً** (الدوال: 21، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نكيس_ديكود_سيد` | `nkeys.decode_seed` | دالة |
| `نكيس_فاليد_بريفيكس_بيت` | `nkeys.valid_prefix_byte` | دالة |
| `نكيس_فاليد_بوبليك_بريفيكس_بيت` | `nkeys.valid_public_prefix_byte` | دالة |
| `نكيس_فروم_سيد` | `nkeys.from_seed` | دالة |
| `نكيس_كرك_16` | `nkeys.crc16` | دالة |
| `نكيس_كرك_16_تشيكسوم` | `nkeys.crc16_checksum` | دالة |
| `نكيس_مفتاح_زوج` | `nkeys.KeyPair` | دالة |
| `نكيس_مفتاح_زوج_سيجن` | `nkeys.KeyPair.sign` | دالة |
| `نكيس_مفتاح_زوج_فيريفي` | `nkeys.KeyPair.verify` | دالة |
| `نكيس_مفتاح_زوج_ويب` | `nkeys.KeyPair.wipe` | دالة |
| `نكيس_نكيس_خطأ` | `nkeys.NkeysError` | دالة |
| `نكيس_ير_بوبليك_مفتاح_فقط` | `nkeys.ErrPublicKeyOnly` | دالة |
| `نكيس_ير_كانوت_سيجن` | `nkeys.ErrCannotSign` | دالة |
| `نكيس_ير_ينفاليد_بريفيكس_بيت` | `nkeys.ErrInvalidPrefixByte` | دالة |
| `نكيس_ير_ينفاليد_بوبليك_مفتاح` | `nkeys.ErrInvalidPublicKey` | دالة |
| `نكيس_ير_ينفاليد_سيجناتور` | `nkeys.ErrInvalidSignature` | دالة |
| `نكيس_ير_ينفاليد_سيد` | `nkeys.ErrInvalidSeed` | دالة |
| `نكيس_ير_ينفاليد_سيد_طول` | `nkeys.ErrInvalidSeedLen` | دالة |
| `نكيس_ير_ينفاليد_مفتاح` | `nkeys.ErrInvalidKey` | دالة |
| `نكيس_ير_ينفاليد_ينكودينج` | `nkeys.ErrInvalidEncoding` | دالة |
| `نكيس_ينكود_سيد` | `nkeys.encode_seed` | دالة |
| `نكيس_بريفيكس_BYTE_SEED` | `nkeys.PREFIX_BYTE_SEED` | ثابت |
| `نكيس_بريفيكس_BYTE_USER` | `nkeys.PREFIX_BYTE_USER` | ثابت |
| `نكيس_بريفيكس_BYTE_اكاونت` | `nkeys.PREFIX_BYTE_ACCOUNT` | ثابت |
| `نكيس_بريفيكس_BYTE_بريفات` | `nkeys.PREFIX_BYTE_PRIVATE` | ثابت |
| `نكيس_بريفيكس_BYTE_سيرفير` | `nkeys.PREFIX_BYTE_SERVER` | ثابت |
| `نكيس_بريفيكس_BYTE_كلوستير` | `nkeys.PREFIX_BYTE_CLUSTER` | ثابت |
| `نكيس_بريفيكس_BYTE_وبيراتور` | `nkeys.PREFIX_BYTE_OPERATOR` | ثابت |
