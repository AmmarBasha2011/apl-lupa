"""مولّد تلقائياً — مكتبة lupa لـ APL.

مكتبة lupa للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lupa، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LUPA_FUNCS = {
    "لوبا_الو_لوا_مودول_لودينج": "lupa.allow_lua_module_loading",
    "لوبا_لوا_51_فاست_R_قفل": "lupa.lua51.FastRLock",
    "لوبا_لوا_51_فاست_R_قفل_اكوير": "lupa.lua51.FastRLock.acquire",
    "لوبا_لوا_51_فاست_R_قفل_ريليس": "lupa.lua51.FastRLock.release",
    "لوبا_لوا_51_لوا_خطأ": "lupa.lua51.LuaError",
    "لوبا_لوا_51_لوا_رونتيم": "lupa.lua51.LuaRuntime",
    "لوبا_لوا_51_لوا_رونتيم_تابل": "lupa.lua51.LuaRuntime.table",
    "لوبا_لوا_51_لوا_رونتيم_تابل_فروم": "lupa.lua51.LuaRuntime.table_from",
    "لوبا_لوا_51_لوا_رونتيم_جكوليكت": "lupa.lua51.LuaRuntime.gccollect",
    "لوبا_لوا_51_لوا_رونتيم_جلب_أقصى_ميموري": "lupa.lua51.LuaRuntime.get_max_memory",
    "لوبا_لوا_51_لوا_رونتيم_جلب_ميموري_وسيد": "lupa.lua51.LuaRuntime.get_memory_used",
    "لوبا_لوا_51_لوا_رونتيم_جلوبالس": "lupa.lua51.LuaRuntime.globals",
    "لوبا_لوا_51_لوا_رونتيم_ريكوير": "lupa.lua51.LuaRuntime.require",
    "لوبا_لوا_51_لوا_رونتيم_ضبط_أقصى_ميموري": "lupa.lua51.LuaRuntime.set_max_memory",
    "لوبا_لوا_51_لوا_رونتيم_ضبط_وفيرفلو_هاندلير": "lupa.lua51.LuaRuntime.set_overflow_handler",
    "لوبا_لوا_51_لوا_رونتيم_كومبيل": "lupa.lua51.LuaRuntime.compile",
    "لوبا_لوا_51_لوا_رونتيم_نوجك": "lupa.lua51.LuaRuntime.nogc",
    "لوبا_لوا_51_لوا_رونتيم_يفال": "lupa.lua51.LuaRuntime.eval",
    "لوبا_لوا_51_لوا_رونتيم_يكسيكوت": "lupa.lua51.LuaRuntime.execute",
    "لوبا_لوا_51_لوا_سينتاكس_خطأ": "lupa.lua51.LuaSyntaxError",
    "لوبا_لوا_51_لوا_ميموري_خطأ": "lupa.lua51.LuaMemoryError",
    "لوبا_لوا_52_فاست_R_قفل": "lupa.lua52.FastRLock",
    "لوبا_لوا_52_فاست_R_قفل_اكوير": "lupa.lua52.FastRLock.acquire",
    "لوبا_لوا_52_فاست_R_قفل_ريليس": "lupa.lua52.FastRLock.release",
    "لوبا_لوا_52_لوا_خطأ": "lupa.lua52.LuaError",
    "لوبا_لوا_52_لوا_رونتيم": "lupa.lua52.LuaRuntime",
    "لوبا_لوا_52_لوا_رونتيم_تابل": "lupa.lua52.LuaRuntime.table",
    "لوبا_لوا_52_لوا_رونتيم_تابل_فروم": "lupa.lua52.LuaRuntime.table_from",
    "لوبا_لوا_52_لوا_رونتيم_جكوليكت": "lupa.lua52.LuaRuntime.gccollect",
    "لوبا_لوا_52_لوا_رونتيم_جلب_أقصى_ميموري": "lupa.lua52.LuaRuntime.get_max_memory",
    "لوبا_لوا_52_لوا_رونتيم_جلب_ميموري_وسيد": "lupa.lua52.LuaRuntime.get_memory_used",
    "لوبا_لوا_52_لوا_رونتيم_جلوبالس": "lupa.lua52.LuaRuntime.globals",
    "لوبا_لوا_52_لوا_رونتيم_ريكوير": "lupa.lua52.LuaRuntime.require",
    "لوبا_لوا_52_لوا_رونتيم_ضبط_أقصى_ميموري": "lupa.lua52.LuaRuntime.set_max_memory",
    "لوبا_لوا_52_لوا_رونتيم_ضبط_وفيرفلو_هاندلير": "lupa.lua52.LuaRuntime.set_overflow_handler",
    "لوبا_لوا_52_لوا_رونتيم_كومبيل": "lupa.lua52.LuaRuntime.compile",
    "لوبا_لوا_52_لوا_رونتيم_نوجك": "lupa.lua52.LuaRuntime.nogc",
    "لوبا_لوا_52_لوا_رونتيم_يفال": "lupa.lua52.LuaRuntime.eval",
    "لوبا_لوا_52_لوا_رونتيم_يكسيكوت": "lupa.lua52.LuaRuntime.execute",
    "لوبا_لوا_52_لوا_سينتاكس_خطأ": "lupa.lua52.LuaSyntaxError",
    "لوبا_لوا_52_لوا_ميموري_خطأ": "lupa.lua52.LuaMemoryError",
    "لوبا_لوا_53_فاست_R_قفل": "lupa.lua53.FastRLock",
    "لوبا_لوا_53_فاست_R_قفل_اكوير": "lupa.lua53.FastRLock.acquire",
    "لوبا_لوا_53_فاست_R_قفل_ريليس": "lupa.lua53.FastRLock.release",
    "لوبا_لوا_53_لوا_خطأ": "lupa.lua53.LuaError",
    "لوبا_لوا_53_لوا_رونتيم": "lupa.lua53.LuaRuntime",
    "لوبا_لوا_53_لوا_رونتيم_تابل": "lupa.lua53.LuaRuntime.table",
    "لوبا_لوا_53_لوا_رونتيم_تابل_فروم": "lupa.lua53.LuaRuntime.table_from",
    "لوبا_لوا_53_لوا_رونتيم_جكوليكت": "lupa.lua53.LuaRuntime.gccollect",
    "لوبا_لوا_53_لوا_رونتيم_جلب_أقصى_ميموري": "lupa.lua53.LuaRuntime.get_max_memory",
    "لوبا_لوا_53_لوا_رونتيم_جلب_ميموري_وسيد": "lupa.lua53.LuaRuntime.get_memory_used",
    "لوبا_لوا_53_لوا_رونتيم_جلوبالس": "lupa.lua53.LuaRuntime.globals",
    "لوبا_لوا_53_لوا_رونتيم_ريكوير": "lupa.lua53.LuaRuntime.require",
    "لوبا_لوا_53_لوا_رونتيم_ضبط_أقصى_ميموري": "lupa.lua53.LuaRuntime.set_max_memory",
    "لوبا_لوا_53_لوا_رونتيم_ضبط_وفيرفلو_هاندلير": "lupa.lua53.LuaRuntime.set_overflow_handler",
    "لوبا_لوا_53_لوا_رونتيم_كومبيل": "lupa.lua53.LuaRuntime.compile",
    "لوبا_لوا_53_لوا_رونتيم_نوجك": "lupa.lua53.LuaRuntime.nogc",
    "لوبا_لوا_53_لوا_رونتيم_يفال": "lupa.lua53.LuaRuntime.eval",
    "لوبا_لوا_53_لوا_رونتيم_يكسيكوت": "lupa.lua53.LuaRuntime.execute",
    "لوبا_لوا_53_لوا_سينتاكس_خطأ": "lupa.lua53.LuaSyntaxError",
    "لوبا_لوا_53_لوا_ميموري_خطأ": "lupa.lua53.LuaMemoryError",
    "لوبا_لوا_54_فاست_R_قفل": "lupa.lua54.FastRLock",
    "لوبا_لوا_54_فاست_R_قفل_اكوير": "lupa.lua54.FastRLock.acquire",
    "لوبا_لوا_54_فاست_R_قفل_ريليس": "lupa.lua54.FastRLock.release",
    "لوبا_لوا_54_لوا_خطأ": "lupa.lua54.LuaError",
    "لوبا_لوا_54_لوا_رونتيم": "lupa.lua54.LuaRuntime",
    "لوبا_لوا_54_لوا_رونتيم_تابل": "lupa.lua54.LuaRuntime.table",
    "لوبا_لوا_54_لوا_رونتيم_تابل_فروم": "lupa.lua54.LuaRuntime.table_from",
    "لوبا_لوا_54_لوا_رونتيم_جكوليكت": "lupa.lua54.LuaRuntime.gccollect",
    "لوبا_لوا_54_لوا_رونتيم_جلب_أقصى_ميموري": "lupa.lua54.LuaRuntime.get_max_memory",
    "لوبا_لوا_54_لوا_رونتيم_جلب_ميموري_وسيد": "lupa.lua54.LuaRuntime.get_memory_used",
    "لوبا_لوا_54_لوا_رونتيم_جلوبالس": "lupa.lua54.LuaRuntime.globals",
    "لوبا_لوا_54_لوا_رونتيم_ريكوير": "lupa.lua54.LuaRuntime.require",
    "لوبا_لوا_54_لوا_رونتيم_ضبط_أقصى_ميموري": "lupa.lua54.LuaRuntime.set_max_memory",
    "لوبا_لوا_54_لوا_رونتيم_ضبط_وفيرفلو_هاندلير": "lupa.lua54.LuaRuntime.set_overflow_handler",
    "لوبا_لوا_54_لوا_رونتيم_كومبيل": "lupa.lua54.LuaRuntime.compile",
    "لوبا_لوا_54_لوا_رونتيم_نوجك": "lupa.lua54.LuaRuntime.nogc",
    "لوبا_لوا_54_لوا_رونتيم_يفال": "lupa.lua54.LuaRuntime.eval",
    "لوبا_لوا_54_لوا_رونتيم_يكسيكوت": "lupa.lua54.LuaRuntime.execute",
    "لوبا_لوا_54_لوا_سينتاكس_خطأ": "lupa.lua54.LuaSyntaxError",
    "لوبا_لوا_54_لوا_ميموري_خطأ": "lupa.lua54.LuaMemoryError",
    "لوبا_لوا_55_فاست_R_قفل": "lupa.lua55.FastRLock",
    "لوبا_لوا_55_فاست_R_قفل_اكوير": "lupa.lua55.FastRLock.acquire",
    "لوبا_لوا_55_فاست_R_قفل_ريليس": "lupa.lua55.FastRLock.release",
    "لوبا_لوا_55_لوا_خطأ": "lupa.lua55.LuaError",
    "لوبا_لوا_55_لوا_رونتيم": "lupa.lua55.LuaRuntime",
    "لوبا_لوا_55_لوا_رونتيم_تابل": "lupa.lua55.LuaRuntime.table",
    "لوبا_لوا_55_لوا_رونتيم_تابل_فروم": "lupa.lua55.LuaRuntime.table_from",
    "لوبا_لوا_55_لوا_رونتيم_جكوليكت": "lupa.lua55.LuaRuntime.gccollect",
    "لوبا_لوا_55_لوا_رونتيم_جلب_أقصى_ميموري": "lupa.lua55.LuaRuntime.get_max_memory",
    "لوبا_لوا_55_لوا_رونتيم_جلب_ميموري_وسيد": "lupa.lua55.LuaRuntime.get_memory_used",
    "لوبا_لوا_55_لوا_رونتيم_جلوبالس": "lupa.lua55.LuaRuntime.globals",
    "لوبا_لوا_55_لوا_رونتيم_ريكوير": "lupa.lua55.LuaRuntime.require",
    "لوبا_لوا_55_لوا_رونتيم_ضبط_أقصى_ميموري": "lupa.lua55.LuaRuntime.set_max_memory",
    "لوبا_لوا_55_لوا_رونتيم_ضبط_وفيرفلو_هاندلير": "lupa.lua55.LuaRuntime.set_overflow_handler",
    "لوبا_لوا_55_لوا_رونتيم_كومبيل": "lupa.lua55.LuaRuntime.compile",
    "لوبا_لوا_55_لوا_رونتيم_نوجك": "lupa.lua55.LuaRuntime.nogc",
    "لوبا_لوا_55_لوا_رونتيم_يفال": "lupa.lua55.LuaRuntime.eval",
    "لوبا_لوا_55_لوا_رونتيم_يكسيكوت": "lupa.lua55.LuaRuntime.execute",
    "لوبا_لوا_55_لوا_سينتاكس_خطأ": "lupa.lua55.LuaSyntaxError",
    "لوبا_لوا_55_لوا_ميموري_خطأ": "lupa.lua55.LuaMemoryError",
    "لوبا_لواجيت_20_فاست_R_قفل": "lupa.luajit20.FastRLock",
    "لوبا_لواجيت_20_فاست_R_قفل_اكوير": "lupa.luajit20.FastRLock.acquire",
    "لوبا_لواجيت_20_فاست_R_قفل_ريليس": "lupa.luajit20.FastRLock.release",
    "لوبا_لواجيت_20_لوا_خطأ": "lupa.luajit20.LuaError",
    "لوبا_لواجيت_20_لوا_رونتيم": "lupa.luajit20.LuaRuntime",
    "لوبا_لواجيت_20_لوا_رونتيم_تابل": "lupa.luajit20.LuaRuntime.table",
    "لوبا_لواجيت_20_لوا_رونتيم_تابل_فروم": "lupa.luajit20.LuaRuntime.table_from",
    "لوبا_لواجيت_20_لوا_رونتيم_جكوليكت": "lupa.luajit20.LuaRuntime.gccollect",
    "لوبا_لواجيت_20_لوا_رونتيم_جلب_أقصى_ميموري": "lupa.luajit20.LuaRuntime.get_max_memory",
    "لوبا_لواجيت_20_لوا_رونتيم_جلب_ميموري_وسيد": "lupa.luajit20.LuaRuntime.get_memory_used",
    "لوبا_لواجيت_20_لوا_رونتيم_جلوبالس": "lupa.luajit20.LuaRuntime.globals",
    "لوبا_لواجيت_20_لوا_رونتيم_ريكوير": "lupa.luajit20.LuaRuntime.require",
    "لوبا_لواجيت_20_لوا_رونتيم_ضبط_أقصى_ميموري": "lupa.luajit20.LuaRuntime.set_max_memory",
    "لوبا_لواجيت_20_لوا_رونتيم_ضبط_وفيرفلو_هاندلير": "lupa.luajit20.LuaRuntime.set_overflow_handler",
    "لوبا_لواجيت_20_لوا_رونتيم_كومبيل": "lupa.luajit20.LuaRuntime.compile",
    "لوبا_لواجيت_20_لوا_رونتيم_نوجك": "lupa.luajit20.LuaRuntime.nogc",
    "لوبا_لواجيت_20_لوا_رونتيم_يفال": "lupa.luajit20.LuaRuntime.eval",
    "لوبا_لواجيت_20_لوا_رونتيم_يكسيكوت": "lupa.luajit20.LuaRuntime.execute",
    "لوبا_لواجيت_20_لوا_سينتاكس_خطأ": "lupa.luajit20.LuaSyntaxError",
    "لوبا_لواجيت_20_لوا_ميموري_خطأ": "lupa.luajit20.LuaMemoryError",
    "لوبا_لواجيت_21_فاست_R_قفل": "lupa.luajit21.FastRLock",
    "لوبا_لواجيت_21_فاست_R_قفل_اكوير": "lupa.luajit21.FastRLock.acquire",
    "لوبا_لواجيت_21_فاست_R_قفل_ريليس": "lupa.luajit21.FastRLock.release",
    "لوبا_لواجيت_21_لوا_خطأ": "lupa.luajit21.LuaError",
    "لوبا_لواجيت_21_لوا_رونتيم": "lupa.luajit21.LuaRuntime",
    "لوبا_لواجيت_21_لوا_رونتيم_تابل": "lupa.luajit21.LuaRuntime.table",
    "لوبا_لواجيت_21_لوا_رونتيم_تابل_فروم": "lupa.luajit21.LuaRuntime.table_from",
    "لوبا_لواجيت_21_لوا_رونتيم_جكوليكت": "lupa.luajit21.LuaRuntime.gccollect",
    "لوبا_لواجيت_21_لوا_رونتيم_جلب_أقصى_ميموري": "lupa.luajit21.LuaRuntime.get_max_memory",
    "لوبا_لواجيت_21_لوا_رونتيم_جلب_ميموري_وسيد": "lupa.luajit21.LuaRuntime.get_memory_used",
    "لوبا_لواجيت_21_لوا_رونتيم_جلوبالس": "lupa.luajit21.LuaRuntime.globals",
    "لوبا_لواجيت_21_لوا_رونتيم_ريكوير": "lupa.luajit21.LuaRuntime.require",
    "لوبا_لواجيت_21_لوا_رونتيم_ضبط_أقصى_ميموري": "lupa.luajit21.LuaRuntime.set_max_memory",
    "لوبا_لواجيت_21_لوا_رونتيم_ضبط_وفيرفلو_هاندلير": "lupa.luajit21.LuaRuntime.set_overflow_handler",
    "لوبا_لواجيت_21_لوا_رونتيم_كومبيل": "lupa.luajit21.LuaRuntime.compile",
    "لوبا_لواجيت_21_لوا_رونتيم_نوجك": "lupa.luajit21.LuaRuntime.nogc",
    "لوبا_لواجيت_21_لوا_رونتيم_يفال": "lupa.luajit21.LuaRuntime.eval",
    "لوبا_لواجيت_21_لوا_رونتيم_يكسيكوت": "lupa.luajit21.LuaRuntime.execute",
    "لوبا_لواجيت_21_لوا_سينتاكس_خطأ": "lupa.luajit21.LuaSyntaxError",
    "لوبا_لواجيت_21_لوا_ميموري_خطأ": "lupa.luajit21.LuaMemoryError",
}

LUPA_CONSTS = {
    "لوبا_لوا_51_LUA_ماكسينتيجير": "lupa.lua51.LUA_MAXINTEGER",
    "لوبا_لوا_51_LUA_مينينتيجير": "lupa.lua51.LUA_MININTEGER",
    "لوبا_لوا_52_LUA_ماكسينتيجير": "lupa.lua52.LUA_MAXINTEGER",
    "لوبا_لوا_52_LUA_مينينتيجير": "lupa.lua52.LUA_MININTEGER",
    "لوبا_لوا_53_LUA_ماكسينتيجير": "lupa.lua53.LUA_MAXINTEGER",
    "لوبا_لوا_53_LUA_مينينتيجير": "lupa.lua53.LUA_MININTEGER",
    "لوبا_لوا_54_LUA_ماكسينتيجير": "lupa.lua54.LUA_MAXINTEGER",
    "لوبا_لوا_54_LUA_مينينتيجير": "lupa.lua54.LUA_MININTEGER",
    "لوبا_لوا_55_LUA_ماكسينتيجير": "lupa.lua55.LUA_MAXINTEGER",
    "لوبا_لوا_55_LUA_مينينتيجير": "lupa.lua55.LUA_MININTEGER",
    "لوبا_لواجيت_20_LUA_ماكسينتيجير": "lupa.luajit20.LUA_MAXINTEGER",
    "لوبا_لواجيت_20_LUA_مينينتيجير": "lupa.luajit20.LUA_MININTEGER",
    "لوبا_لواجيت_21_LUA_ماكسينتيجير": "lupa.luajit21.LUA_MAXINTEGER",
    "لوبا_لواجيت_21_LUA_مينينتيجير": "lupa.luajit21.LUA_MININTEGER",
}

IMPORT_MODULES = ['lupa', 'lupa.lua51', 'lupa.lua52', 'lupa.lua53', 'lupa.lua54', 'lupa.lua55', 'lupa.luajit20', 'lupa.luajit21']
IMPORT_CHECK = r"(?<![\w.])(?:lupa)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LUPA_HELP = [
    "# lupa - مكتبة lupa للغة APL",
]

_LUPA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lupa_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LUPA_CONSTS:
        return LUPA_CONSTS[word]
    if word in LUPA_FUNCS:
        return LUPA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LUPA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LUPA_TOKEN.sub(_lupa_replace, text)
