"""مولّد تلقائياً — مكتبة blosc لـ APL.

مكتبة blosc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية blosc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BLOSC_FUNCS = {
    "بلوسك_بلوسك_يكستينسيون_اسم_إلى_كود": "blosc.blosc_extension.name_to_code",
    "بلوسك_بلوسك_يكستينسيون_جلب_بلوكسيز": "blosc.blosc_extension.get_blocksize",
    "بلوسك_بلوسك_يكستينسيون_جلب_كبوفير_سيزيس": "blosc.blosc_extension.get_cbuffer_sizes",
    "بلوسك_بلوسك_يكستينسيون_جلب_كليب": "blosc.blosc_extension.get_clib",
    "بلوسك_بلوسك_يكستينسيون_ديستروي": "blosc.blosc_extension.destroy",
    "بلوسك_بلوسك_يكستينسيون_ديكومبريس": "blosc.blosc_extension.decompress",
    "بلوسك_بلوسك_يكستينسيون_ديكومبريس_بتر": "blosc.blosc_extension.decompress_ptr",
    "بلوسك_بلوسك_يكستينسيون_ضبط_بلوكسيز": "blosc.blosc_extension.set_blocksize",
    "بلوسك_بلوسك_يكستينسيون_ضبط_ريليسيجيل": "blosc.blosc_extension.set_releasegil",
    "بلوسك_بلوسك_يكستينسيون_ضبط_نثريدس": "blosc.blosc_extension.set_nthreads",
    "بلوسك_بلوسك_يكستينسيون_فري_ريساورسيس": "blosc.blosc_extension.free_resources",
    "بلوسك_بلوسك_يكستينسيون_كبوفير_فاليدات": "blosc.blosc_extension.cbuffer_validate",
    "بلوسك_بلوسك_يكستينسيون_كليب_معلومات": "blosc.blosc_extension.clib_info",
    "بلوسك_بلوسك_يكستينسيون_كود_إلى_اسم": "blosc.blosc_extension.code_to_name",
    "بلوسك_بلوسك_يكستينسيون_كومبريس": "blosc.blosc_extension.compress",
    "بلوسك_بلوسك_يكستينسيون_كومبريس_بتر": "blosc.blosc_extension.compress_ptr",
    "بلوسك_بلوسك_يكستينسيون_كومبريسور_قائمة": "blosc.blosc_extension.compressor_list",
    "بلوسك_بلوسك_يكستينسيون_ينيت": "blosc.blosc_extension.init",
    "بلوسك_توبليفيل_اسم_إلى_كود": "blosc.toplevel.name_to_code",
    "بلوسك_توبليفيل_باك_اري": "blosc.toplevel.pack_array",
    "بلوسك_توبليفيل_برينت_فيرسيونس": "blosc.toplevel.print_versions",
    "بلوسك_توبليفيل_جلب_بلوكسيز": "blosc.toplevel.get_blocksize",
    "بلوسك_توبليفيل_جلب_كبوفير_سيزيس": "blosc.toplevel.get_cbuffer_sizes",
    "بلوسك_توبليفيل_جلب_كليب": "blosc.toplevel.get_clib",
    "بلوسك_توبليفيل_حمّل_تيستس": "blosc.toplevel.load_tests",
    "بلوسك_توبليفيل_ديتيكت_رقم_من_كوريس": "blosc.toplevel.detect_number_of_cores",
    "بلوسك_توبليفيل_ديكومبريس": "blosc.toplevel.decompress",
    "بلوسك_توبليفيل_ديكومبريس_بتر": "blosc.toplevel.decompress_ptr",
    "بلوسك_توبليفيل_ضبط_بلوكسيز": "blosc.toplevel.set_blocksize",
    "بلوسك_توبليفيل_ضبط_ريليسيجيل": "blosc.toplevel.set_releasegil",
    "بلوسك_توبليفيل_ضبط_نثريدس": "blosc.toplevel.set_nthreads",
    "بلوسك_توبليفيل_فري_ريساورسيس": "blosc.toplevel.free_resources",
    "بلوسك_توبليفيل_كبوفير_فاليدات": "blosc.toplevel.cbuffer_validate",
    "بلوسك_توبليفيل_كليب_معلومات": "blosc.toplevel.clib_info",
    "بلوسك_توبليفيل_كود_إلى_اسم": "blosc.toplevel.code_to_name",
    "بلوسك_توبليفيل_كومبريس": "blosc.toplevel.compress",
    "بلوسك_توبليفيل_كومبريس_بتر": "blosc.toplevel.compress_ptr",
    "بلوسك_توبليفيل_كومبريسور_قائمة": "blosc.toplevel.compressor_list",
    "بلوسك_توبليفيل_وس_ريليس_بريتي_اسم": "blosc.toplevel.os_release_pretty_name",
    "بلوسك_توبليفيل_ونباك_اري": "blosc.toplevel.unpack_array",
}

BLOSC_CONSTS = {
    "بلوسك_BLOSC_MAX_بوفيرسيز": "blosc.BLOSC_MAX_BUFFERSIZE",
    "بلوسك_BLOSC_MAX_تيبيسيز": "blosc.BLOSC_MAX_TYPESIZE",
    "بلوسك_BLOSC_MAX_ثريدس": "blosc.BLOSC_MAX_THREADS",
    "بلوسك_BLOSC_فيرسيون_DATE": "blosc.BLOSC_VERSION_DATE",
    "بلوسك_BLOSC_فيرسيون_نص": "blosc.BLOSC_VERSION_STRING",
    "بلوسك_MAX_بوفيرسيز": "blosc.MAX_BUFFERSIZE",
    "بلوسك_MAX_تيبيسيز": "blosc.MAX_TYPESIZE",
    "بلوسك_MAX_ثريدس": "blosc.MAX_THREADS",
    "بلوسك_بلوسك_يكستينسيون_BLOSC_MAX_بوفيرسيز": "blosc.blosc_extension.BLOSC_MAX_BUFFERSIZE",
    "بلوسك_بلوسك_يكستينسيون_BLOSC_MAX_تيبيسيز": "blosc.blosc_extension.BLOSC_MAX_TYPESIZE",
    "بلوسك_بلوسك_يكستينسيون_BLOSC_MAX_ثريدس": "blosc.blosc_extension.BLOSC_MAX_THREADS",
    "بلوسك_بلوسك_يكستينسيون_BLOSC_بيتشوفل": "blosc.blosc_extension.BLOSC_BITSHUFFLE",
    "بلوسك_بلوسك_يكستينسيون_BLOSC_شوفل": "blosc.blosc_extension.BLOSC_SHUFFLE",
    "بلوسك_بلوسك_يكستينسيون_BLOSC_فيرسيون_DATE": "blosc.blosc_extension.BLOSC_VERSION_DATE",
    "بلوسك_بلوسك_يكستينسيون_BLOSC_فيرسيون_نص": "blosc.blosc_extension.BLOSC_VERSION_STRING",
    "بلوسك_بلوسك_يكستينسيون_BLOSC_نوشوفل": "blosc.blosc_extension.BLOSC_NOSHUFFLE",
    "بلوسك_بيتشوفل": "blosc.BITSHUFFLE",
    "بلوسك_شوفل": "blosc.SHUFFLE",
    "بلوسك_فيرسيون_DATE": "blosc.VERSION_DATE",
    "بلوسك_فيرسيون_نص": "blosc.VERSION_STRING",
    "بلوسك_نوشوفل": "blosc.NOSHUFFLE",
}

IMPORT_MODULES = ['blosc', 'blosc.blosc_extension', 'blosc.toplevel']
IMPORT_CHECK = r"(?<![\w.])(?:blosc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BLOSC_HELP = [
    "# blosc - مكتبة blosc للغة APL",
]

_BLOSC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _blosc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BLOSC_CONSTS:
        return BLOSC_CONSTS[word]
    if word in BLOSC_FUNCS:
        return BLOSC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BLOSC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BLOSC_TOKEN.sub(_blosc_replace, text)
