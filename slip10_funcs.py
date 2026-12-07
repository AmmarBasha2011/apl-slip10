"""مولّد تلقائياً — مكتبة slip10 لـ APL.

مكتبة slip10 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية slip10، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SLIP10_FUNCS = {
    "سليب_10_أساس_58_ب_58_ديكود": "slip10.base58.b58decode",
    "سليب_10_أساس_58_ب_58_ديكود_تشيك": "slip10.base58.b58decode_check",
    "سليب_10_أساس_58_ب_58_ديكود_صحيح": "slip10.base58.b58decode_int",
    "سليب_10_أساس_58_ب_58_ينكود": "slip10.base58.b58encode",
    "سليب_10_أساس_58_ب_58_ينكود_تشيك": "slip10.base58.b58encode_check",
    "سليب_10_أساس_58_ب_58_ينكود_صحيح": "slip10.base58.b58encode_int",
    "سليب_10_أساس_58_سكروب_ينبوت": "slip10.base58.scrub_input",
    "سليب_10_ريبيمد_160_رول": "slip10.ripemd160.rol",
    "سليب_10_ريبيمد_160_ريبيمد_160": "slip10.ripemd160.ripemd160",
    "سليب_10_ريبيمد_160_في": "slip10.ripemd160.fi",
    "سليب_10_ريبيمد_160_كومبريس": "slip10.ripemd160.compress",
    "سليب_10_سليب_10_بارسينج_خطأ": "slip10.slip10.ParsingError",
    "سليب_10_سليب_10_بريفات_ديريفاتيون_خطأ": "slip10.slip10.PrivateDerivationError",
    "سليب_10_سليب_10_سليب10": "slip10.slip10.SLIP10",
    "سليب_10_سليب_10_سليب10_جلب_بريفكي_فروم_مسار": "slip10.slip10.SLIP10.get_privkey_from_path",
    "سليب_10_سليب_10_سليب10_جلب_بوبكي_فروم_مسار": "slip10.slip10.SLIP10.get_pubkey_from_path",
    "سليب_10_سليب_10_سليب10_جلب_تشيلد_فروم_مسار": "slip10.slip10.SLIP10.get_child_from_path",
    "سليب_10_سليب_10_سليب10_جلب_فينجيربرينت": "slip10.slip10.SLIP10.get_fingerprint",
    "سليب_10_سليب_10_سليب10_جلب_كسبريف": "slip10.slip10.SLIP10.get_xpriv",
    "سليب_10_سليب_10_سليب10_جلب_كسبريف_بايتات": "slip10.slip10.SLIP10.get_xpriv_bytes",
    "سليب_10_سليب_10_سليب10_جلب_كسبريف_فروم_مسار": "slip10.slip10.SLIP10.get_xpriv_from_path",
    "سليب_10_سليب_10_سليب10_جلب_كسبوب": "slip10.slip10.SLIP10.get_xpub",
    "سليب_10_سليب_10_سليب10_جلب_كسبوب_بايتات": "slip10.slip10.SLIP10.get_xpub_bytes",
    "سليب_10_سليب_10_سليب10_جلب_كسبوب_فروم_مسار": "slip10.slip10.SLIP10.get_xpub_from_path",
    "سليب_10_سليب_10_سليب10_جلب_يكستينديد_بريفكي_فروم_مسار": "slip10.slip10.SLIP10.get_extended_privkey_from_path",
    "سليب_10_سليب_10_سليب10_جلب_يكستينديد_بوبكي_فروم_مسار": "slip10.slip10.SLIP10.get_extended_pubkey_from_path",
    "سليب_10_سليب_10_سليب10_فروم_سيد": "slip10.slip10.SLIP10.from_seed",
    "سليب_10_سليب_10_سليب10_فروم_كسبريف": "slip10.slip10.SLIP10.from_xpriv",
    "سليب_10_سليب_10_سليب10_فروم_كسبوب": "slip10.slip10.SLIP10.from_xpub",
    "سليب_10_سليب_10_سيرياليزاتيون_خطأ": "slip10.slip10.SerializationError",
    "سليب_10_سليب_10_ينفاليد_ينبوت_خطأ": "slip10.slip10.InvalidInputError",
    "سليب_10_وتيلس_SLIP_10_ديريفاتيون_خطأ": "slip10.utils.SLIP10DerivationError",
    "سليب_10_وتيلس_ويرستراس_كورف": "slip10.utils.WeierstrassCurve",
    "سليب_10_وتيلس_ويرستراس_كورف_أضف_بوينتس": "slip10.utils.WeierstrassCurve.add_points",
    "سليب_10_وتيلس_ويرستراس_كورف_بريفكي_إلى_بوبكي": "slip10.utils.WeierstrassCurve.privkey_to_pubkey",
    "سليب_10_وتيلس_ويرستراس_كورف_بريفكي_هل_فاليد": "slip10.utils.WeierstrassCurve.privkey_is_valid",
    "سليب_10_وتيلس_ويرستراس_كورف_بوبكي_هل_فاليد": "slip10.utils.WeierstrassCurve.pubkey_is_valid",
    "سليب_10_وتيلس_ويرستراس_كورف_جينيرات_ماستير": "slip10.utils.WeierstrassCurve.generate_master",
    "سليب_10_وتيلس_ويرستراس_كورف_ديريف_بريفات_تشيلد": "slip10.utils.WeierstrassCurve.derive_private_child",
    "سليب_10_وتيلس_ويرستراس_كورف_ديريف_بوبليك_تشيلد": "slip10.utils.WeierstrassCurve.derive_public_child",
    "سليب_10_وتيلس_ويرستراس_كورف_مولتيبلي_جينيراتور": "slip10.utils.WeierstrassCurve.multiply_generator",
    "سليب_10_وتيلس_يدواردس_كورف": "slip10.utils.EdwardsCurve",
    "سليب_10_وتيلس_يدواردس_كورف_بريفكي_إلى_بوبكي": "slip10.utils.EdwardsCurve.privkey_to_pubkey",
    "سليب_10_وتيلس_يدواردس_كورف_بريفكي_هل_فاليد": "slip10.utils.EdwardsCurve.privkey_is_valid",
    "سليب_10_وتيلس_يدواردس_كورف_بوبكي_هل_فاليد": "slip10.utils.EdwardsCurve.pubkey_is_valid",
    "سليب_10_وتيلس_يدواردس_كورف_جينيرات_ماستير": "slip10.utils.EdwardsCurve.generate_master",
    "سليب_10_وتيلس_يدواردس_كورف_ديريف_بريفات_تشيلد": "slip10.utils.EdwardsCurve.derive_private_child",
    "سليب_10_وتيلس_يدواردس_كورف_ديريف_بوبليك_تشيلد": "slip10.utils.EdwardsCurve.derive_public_child",
}

SLIP10_CONSTS = {
    "سليب_10_أساس_58_XRP_الفابيت": "slip10.base58.XRP_ALPHABET",
    "سليب_10_أساس_58_بيتكوين_الفابيت": "slip10.base58.BITCOIN_ALPHABET",
    "سليب_10_أساس_58_ريبل_الفابيت": "slip10.base58.RIPPLE_ALPHABET",
    "سليب_10_سليب_10_هاردينيد_INDEX": "slip10.slip10.HARDENED_INDEX",
    "سليب_10_هاردينيد_INDEX": "slip10.HARDENED_INDEX",
    "سليب_10_وتيلس_هاردينيد_INDEX": "slip10.utils.HARDENED_INDEX",
}

IMPORT_MODULES = ['slip10', 'slip10.base58', 'slip10.ripemd160', 'slip10.slip10', 'slip10.utils']
IMPORT_CHECK = r"(?<![\w.])(?:slip10)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SLIP10_HELP = [
    "# slip10 - مكتبة slip10 للغة APL",
]

_SLIP10_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _slip10_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SLIP10_CONSTS:
        return SLIP10_CONSTS[word]
    if word in SLIP10_FUNCS:
        return SLIP10_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SLIP10_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SLIP10_TOKEN.sub(_slip10_replace, text)
