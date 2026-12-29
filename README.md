Last updated: 2026-12-07

# مكتبة slip10 للغة APL

مكتبة slip10 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `slip10`.

## التثبيت

```
عمار مكتبة تحميل slip10
```

أو من داخل مشروعك:

```apl
استورد slip10
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `slip10`، فلازم تكون متسطبة:

```
pip install slip10
```

## الكلمات اللي بتضيفها

**54 عنصراً عربياً** (الدوال: 48، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سليب_10_أساس_58_ب_58_ديكود` | `slip10.base58.b58decode` | دالة |
| `سليب_10_أساس_58_ب_58_ديكود_تشيك` | `slip10.base58.b58decode_check` | دالة |
| `سليب_10_أساس_58_ب_58_ديكود_صحيح` | `slip10.base58.b58decode_int` | دالة |
| `سليب_10_أساس_58_ب_58_ينكود` | `slip10.base58.b58encode` | دالة |
| `سليب_10_أساس_58_ب_58_ينكود_تشيك` | `slip10.base58.b58encode_check` | دالة |
| `سليب_10_أساس_58_ب_58_ينكود_صحيح` | `slip10.base58.b58encode_int` | دالة |
| `سليب_10_أساس_58_سكروب_ينبوت` | `slip10.base58.scrub_input` | دالة |
| `سليب_10_ريبيمد_160_رول` | `slip10.ripemd160.rol` | دالة |
| `سليب_10_ريبيمد_160_ريبيمد_160` | `slip10.ripemd160.ripemd160` | دالة |
| `سليب_10_ريبيمد_160_في` | `slip10.ripemd160.fi` | دالة |
| `سليب_10_ريبيمد_160_كومبريس` | `slip10.ripemd160.compress` | دالة |
| `سليب_10_سليب_10_بارسينج_خطأ` | `slip10.slip10.ParsingError` | دالة |
| `سليب_10_سليب_10_بريفات_ديريفاتيون_خطأ` | `slip10.slip10.PrivateDerivationError` | دالة |
| `سليب_10_سليب_10_سليب10` | `slip10.slip10.SLIP10` | دالة |
| `سليب_10_سليب_10_سليب10_جلب_بريفكي_فروم_مسار` | `slip10.slip10.SLIP10.get_privkey_from_path` | دالة |
| `سليب_10_سليب_10_سليب10_جلب_بوبكي_فروم_مسار` | `slip10.slip10.SLIP10.get_pubkey_from_path` | دالة |
| `سليب_10_سليب_10_سليب10_جلب_تشيلد_فروم_مسار` | `slip10.slip10.SLIP10.get_child_from_path` | دالة |
| `سليب_10_سليب_10_سليب10_جلب_فينجيربرينت` | `slip10.slip10.SLIP10.get_fingerprint` | دالة |
| `سليب_10_سليب_10_سليب10_جلب_كسبريف` | `slip10.slip10.SLIP10.get_xpriv` | دالة |
| `سليب_10_سليب_10_سليب10_جلب_كسبريف_بايتات` | `slip10.slip10.SLIP10.get_xpriv_bytes` | دالة |
| `سليب_10_سليب_10_سليب10_جلب_كسبريف_فروم_مسار` | `slip10.slip10.SLIP10.get_xpriv_from_path` | دالة |
| `سليب_10_سليب_10_سليب10_جلب_كسبوب` | `slip10.slip10.SLIP10.get_xpub` | دالة |
| `سليب_10_سليب_10_سليب10_جلب_كسبوب_بايتات` | `slip10.slip10.SLIP10.get_xpub_bytes` | دالة |
| `سليب_10_سليب_10_سليب10_جلب_كسبوب_فروم_مسار` | `slip10.slip10.SLIP10.get_xpub_from_path` | دالة |
| `سليب_10_سليب_10_سليب10_جلب_يكستينديد_بريفكي_فروم_مسار` | `slip10.slip10.SLIP10.get_extended_privkey_from_path` | دالة |
| `سليب_10_سليب_10_سليب10_جلب_يكستينديد_بوبكي_فروم_مسار` | `slip10.slip10.SLIP10.get_extended_pubkey_from_path` | دالة |
| `سليب_10_سليب_10_سليب10_فروم_سيد` | `slip10.slip10.SLIP10.from_seed` | دالة |
| `سليب_10_سليب_10_سليب10_فروم_كسبريف` | `slip10.slip10.SLIP10.from_xpriv` | دالة |
| `سليب_10_سليب_10_سليب10_فروم_كسبوب` | `slip10.slip10.SLIP10.from_xpub` | دالة |
| `سليب_10_سليب_10_سيرياليزاتيون_خطأ` | `slip10.slip10.SerializationError` | دالة |
| `سليب_10_سليب_10_ينفاليد_ينبوت_خطأ` | `slip10.slip10.InvalidInputError` | دالة |
| `سليب_10_وتيلس_SLIP_10_ديريفاتيون_خطأ` | `slip10.utils.SLIP10DerivationError` | دالة |
| `سليب_10_وتيلس_ويرستراس_كورف` | `slip10.utils.WeierstrassCurve` | دالة |
| `سليب_10_وتيلس_ويرستراس_كورف_أضف_بوينتس` | `slip10.utils.WeierstrassCurve.add_points` | دالة |
| `سليب_10_وتيلس_ويرستراس_كورف_بريفكي_إلى_بوبكي` | `slip10.utils.WeierstrassCurve.privkey_to_pubkey` | دالة |
| `سليب_10_وتيلس_ويرستراس_كورف_بريفكي_هل_فاليد` | `slip10.utils.WeierstrassCurve.privkey_is_valid` | دالة |
| `سليب_10_وتيلس_ويرستراس_كورف_بوبكي_هل_فاليد` | `slip10.utils.WeierstrassCurve.pubkey_is_valid` | دالة |
| `سليب_10_وتيلس_ويرستراس_كورف_جينيرات_ماستير` | `slip10.utils.WeierstrassCurve.generate_master` | دالة |
| `سليب_10_وتيلس_ويرستراس_كورف_ديريف_بريفات_تشيلد` | `slip10.utils.WeierstrassCurve.derive_private_child` | دالة |
| `سليب_10_وتيلس_ويرستراس_كورف_ديريف_بوبليك_تشيلد` | `slip10.utils.WeierstrassCurve.derive_public_child` | دالة |
| `سليب_10_وتيلس_ويرستراس_كورف_مولتيبلي_جينيراتور` | `slip10.utils.WeierstrassCurve.multiply_generator` | دالة |
| `سليب_10_وتيلس_يدواردس_كورف` | `slip10.utils.EdwardsCurve` | دالة |
| `سليب_10_وتيلس_يدواردس_كورف_بريفكي_إلى_بوبكي` | `slip10.utils.EdwardsCurve.privkey_to_pubkey` | دالة |
| `سليب_10_وتيلس_يدواردس_كورف_بريفكي_هل_فاليد` | `slip10.utils.EdwardsCurve.privkey_is_valid` | دالة |
| `سليب_10_وتيلس_يدواردس_كورف_بوبكي_هل_فاليد` | `slip10.utils.EdwardsCurve.pubkey_is_valid` | دالة |
| `سليب_10_وتيلس_يدواردس_كورف_جينيرات_ماستير` | `slip10.utils.EdwardsCurve.generate_master` | دالة |
| `سليب_10_وتيلس_يدواردس_كورف_ديريف_بريفات_تشيلد` | `slip10.utils.EdwardsCurve.derive_private_child` | دالة |
| `سليب_10_وتيلس_يدواردس_كورف_ديريف_بوبليك_تشيلد` | `slip10.utils.EdwardsCurve.derive_public_child` | دالة |
| `سليب_10_أساس_58_XRP_الفابيت` | `slip10.base58.XRP_ALPHABET` | ثابت |
| `سليب_10_أساس_58_بيتكوين_الفابيت` | `slip10.base58.BITCOIN_ALPHABET` | ثابت |
| `سليب_10_أساس_58_ريبل_الفابيت` | `slip10.base58.RIPPLE_ALPHABET` | ثابت |
| `سليب_10_سليب_10_هاردينيد_INDEX` | `slip10.slip10.HARDENED_INDEX` | ثابت |
| `سليب_10_هاردينيد_INDEX` | `slip10.HARDENED_INDEX` | ثابت |
| `سليب_10_وتيلس_هاردينيد_INDEX` | `slip10.utils.HARDENED_INDEX` | ثابت |
