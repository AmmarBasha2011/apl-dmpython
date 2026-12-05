"""مولّد تلقائياً — مكتبة dmpython لـ APL.

مكتبة dmPython للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dmPython، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DMPYTHON_FUNCS = {
    "دم_بيثون_BFILE": "dmPython.BFILE",
    "دم_بيثون_BLOB": "dmPython.BLOB",
    "دم_بيثون_CLOB": "dmPython.CLOB",
    "دم_بيثون_DATE": "dmPython.DATE",
    "دم_بيثون_FIXED_بيناري": "dmPython.FIXED_BINARY",
    "دم_بيثون_FIXED_نص": "dmPython.FIXED_STRING",
    "دم_بيثون_LOB": "dmPython.LOB",
    "دم_بيثون_LOB_اقرأ": "dmPython.LOB.read",
    "دم_بيثون_LOB_اكتب": "dmPython.LOB.write",
    "دم_بيثون_LOB_ترونكات": "dmPython.LOB.truncate",
    "دم_بيثون_LOB_حجم": "dmPython.LOB.size",
    "دم_بيثون_LONG_بيناري": "dmPython.LONG_BINARY",
    "دم_بيثون_LONG_نص": "dmPython.LONG_STRING",
    "دم_بيثون_REAL": "dmPython.REAL",
    "دم_بيثون_ROWID": "dmPython.ROWID",
    "دم_بيثون_TIME": "dmPython.TIME",
    "دم_بيثون_TIME_WITH_تيميزون": "dmPython.TIME_WITH_TIMEZONE",
    "دم_بيثون_YEAR_MONTH_ينتيرفال": "dmPython.YEAR_MONTH_INTERVAL",
    "دم_بيثون_بروجرامينج_خطأ": "dmPython.ProgrammingError",
    "دم_بيثون_بولين": "dmPython.BOOLEAN",
    "دم_بيثون_بيانات_خطأ": "dmPython.DataError",
    "دم_بيثون_بيجينت": "dmPython.BIGINT",
    "دم_بيثون_بيناري": "dmPython.BINARY",
    "دم_بيثون_تاريخ_فروم_تيكس": "dmPython.DateFromTicks",
    "دم_بيثون_تيميستامب": "dmPython.TIMESTAMP",
    "دم_بيثون_تيميستامب_WITH_تيميزون": "dmPython.TIMESTAMP_WITH_TIMEZONE",
    "دم_بيثون_تيميستامب_فروم_تيكس": "dmPython.TimestampFromTicks",
    "دم_بيثون_خطأ": "dmPython.Error",
    "دم_بيثون_داتاباس_خطأ": "dmPython.DatabaseError",
    "دم_بيثون_داوبل": "dmPython.DOUBLE",
    "دم_بيثون_دم_خطأ": "dmPython.DmError",
    "دم_بيثون_ديسيمال": "dmPython.DECIMAL",
    "دم_بيثون_رقم": "dmPython.NUMBER",
    "دم_بيثون_كورسور": "dmPython.CURSOR",
    "دم_بيثون_كورسور_جيتفالوي": "dmPython.CURSOR.getvalue",
    "دم_بيثون_كونيكتيون": "dmPython.Connection",
    "دم_بيثون_كونيكتيون_أغلق": "dmPython.Connection.close",
    "دم_بيثون_كونيكتيون_بينج": "dmPython.Connection.ping",
    "دم_بيثون_كونيكتيون_ديبوج": "dmPython.Connection.debug",
    "دم_بيثون_كونيكتيون_ديسكونيكت": "dmPython.Connection.disconnect",
    "دم_بيثون_كونيكتيون_رولباك": "dmPython.Connection.rollback",
    "دم_بيثون_كونيكتيون_شوتدون": "dmPython.Connection.shutdown",
    "دم_بيثون_كونيكتيون_كورسور": "dmPython.Connection.cursor",
    "دم_بيثون_كونيكتيون_كوميت": "dmPython.Connection.commit",
    "دم_بيثون_كونيكتيون_يكسبلين": "dmPython.Connection.explain",
    "دم_بيثون_نص": "dmPython.STRING",
    "دم_بيثون_نص_فروم_بايتات": "dmPython.StringFromBytes",
    "دم_بيثون_نوت_سوبورتيد_خطأ": "dmPython.NotSupportedError",
    "دم_بيثون_وارنينج": "dmPython.Warning",
    "دم_بيثون_وبجيكتفار": "dmPython.OBJECTVAR",
    "دم_بيثون_وبيراتيونال_خطأ": "dmPython.OperationalError",
    "دم_بيثون_وقت_فروم_تيكس": "dmPython.TimeFromTicks",
    "دم_بيثون_ينتيجريتي_خطأ": "dmPython.IntegrityError",
    "دم_بيثون_ينتيرفاك_خطأ": "dmPython.InterfaceError",
    "دم_بيثون_ينتيرفال": "dmPython.INTERVAL",
    "دم_بيثون_ينتيرنال_خطأ": "dmPython.InternalError",
}

DMPYTHON_CONSTS = {
    "دم_بيثون_DEBUG_CLOSE": "dmPython.DEBUG_CLOSE",
    "دم_بيثون_DEBUG_OPEN": "dmPython.DEBUG_OPEN",
    "دم_بيثون_DEBUG_سويتش": "dmPython.DEBUG_SWITCH",
    "دم_بيثون_DEBUG_سيمبل": "dmPython.DEBUG_SIMPLE",
    "دم_بيثون_DSQL_CB_CLOSE": "dmPython.DSQL_CB_CLOSE",
    "دم_بيثون_DSQL_CB_بريسيرف": "dmPython.DSQL_CB_PRESERVE",
    "دم_بيثون_DSQL_FALSE": "dmPython.DSQL_FALSE",
    "دم_بيثون_DSQL_MODE_READ_ONLY": "dmPython.DSQL_MODE_READ_ONLY",
    "دم_بيثون_DSQL_MODE_READ_WRITE": "dmPython.DSQL_MODE_READ_WRITE",
    "دم_بيثون_DSQL_MPP_LOGIN_LOCAL": "dmPython.DSQL_MPP_LOGIN_LOCAL",
    "دم_بيثون_DSQL_MPP_LOGIN_جلوبال": "dmPython.DSQL_MPP_LOGIN_GLOBAL",
    "دم_بيثون_DSQL_TRUE": "dmPython.DSQL_TRUE",
    "دم_بيثون_DSQL_TRX_اكتيف": "dmPython.DSQL_TRX_ACTIVE",
    "دم_بيثون_DSQL_TRX_كومبليت": "dmPython.DSQL_TRX_COMPLETE",
    "دم_بيثون_DSQL_اوتوكوميت_OFF": "dmPython.DSQL_AUTOCOMMIT_OFF",
    "دم_بيثون_DSQL_اوتوكوميت_ON": "dmPython.DSQL_AUTOCOMMIT_ON",
    "دم_بيثون_DSQL_روسيبارات_OFF": "dmPython.DSQL_RWSEPARATE_OFF",
    "دم_بيثون_DSQL_روسيبارات_ON": "dmPython.DSQL_RWSEPARATE_ON",
    "دم_بيثون_ISO_LEVEL_READ_افتراضي": "dmPython.ISO_LEVEL_READ_DEFAULT",
    "دم_بيثون_ISO_LEVEL_READ_كوميتيد": "dmPython.ISO_LEVEL_READ_COMMITTED",
    "دم_بيثون_ISO_LEVEL_READ_ونكوميتيد": "dmPython.ISO_LEVEL_READ_UNCOMMITTED",
    "دم_بيثون_ISO_LEVEL_ريبيتابل_READ": "dmPython.ISO_LEVEL_REPEATABLE_READ",
    "دم_بيثون_ISO_LEVEL_سيرياليزابل": "dmPython.ISO_LEVEL_SERIALIZABLE",
    "دم_بيثون_PG_BIG5": "dmPython.PG_BIG5",
    "دم_بيثون_PG_EUC_JP": "dmPython.PG_EUC_JP",
    "دم_بيثون_PG_EUC_KR": "dmPython.PG_EUC_KR",
    "دم_بيثون_PG_GBK": "dmPython.PG_GBK",
    "دم_بيثون_PG_ISO_8859_1": "dmPython.PG_ISO_8859_1",
    "دم_بيثون_PG_ISO_8859_11": "dmPython.PG_ISO_8859_11",
    "دم_بيثون_PG_ISO_8859_9": "dmPython.PG_ISO_8859_9",
    "دم_بيثون_PG_KOI8R": "dmPython.PG_KOI8R",
    "دم_بيثون_PG_SQL_ASCII": "dmPython.PG_SQL_ASCII",
    "دم_بيثون_PG_UTF8": "dmPython.PG_UTF8",
    "دم_بيثون_PG_جب18030": "dmPython.PG_GB18030",
    "دم_بيثون_شوتدون_ABORT": "dmPython.SHUTDOWN_ABORT",
    "دم_بيثون_شوتدون_افتراضي": "dmPython.SHUTDOWN_DEFAULT",
    "دم_بيثون_شوتدون_ترانساكتيونال": "dmPython.SHUTDOWN_TRANSACTIONAL",
    "دم_بيثون_شوتدون_نورمال": "dmPython.SHUTDOWN_NORMAL",
    "دم_بيثون_شوتدون_يميديات": "dmPython.SHUTDOWN_IMMEDIATE",
    "دم_بيثون_لانجواج_CN": "dmPython.LANGUAGE_CN",
    "دم_بيثون_لانجواج_CNT_HK": "dmPython.LANGUAGE_CNT_HK",
    "دم_بيثون_لانجواج_EN": "dmPython.LANGUAGE_EN",
}

IMPORT_MODULES = ['dmPython']
IMPORT_CHECK = r"(?<![\w.])(?:dmPython)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DMPYTHON_HELP = [
    "# dmpython - مكتبة dmPython للغة APL",
]

_DMPYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dmpython_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DMPYTHON_CONSTS:
        return DMPYTHON_CONSTS[word]
    if word in DMPYTHON_FUNCS:
        return DMPYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DMPYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DMPYTHON_TOKEN.sub(_dmpython_replace, text)
