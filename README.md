Last updated: 2026-12-05

# مكتبة dmpython للغة APL

مكتبة dmPython للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dmPython`.

## التثبيت

```
عمار مكتبة تحميل dmpython
```

أو من داخل مشروعك:

```apl
استورد dmPython
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dmPython`، فلازم تكون متسطبة:

```
pip install dmpython
```

## الكلمات اللي بتضيفها

**98 عنصراً عربياً** (الدوال: 56، الثوابت: 42).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دم_بيثون_BFILE` | `dmPython.BFILE` | دالة |
| `دم_بيثون_BLOB` | `dmPython.BLOB` | دالة |
| `دم_بيثون_CLOB` | `dmPython.CLOB` | دالة |
| `دم_بيثون_DATE` | `dmPython.DATE` | دالة |
| `دم_بيثون_FIXED_بيناري` | `dmPython.FIXED_BINARY` | دالة |
| `دم_بيثون_FIXED_نص` | `dmPython.FIXED_STRING` | دالة |
| `دم_بيثون_LOB` | `dmPython.LOB` | دالة |
| `دم_بيثون_LOB_اقرأ` | `dmPython.LOB.read` | دالة |
| `دم_بيثون_LOB_اكتب` | `dmPython.LOB.write` | دالة |
| `دم_بيثون_LOB_ترونكات` | `dmPython.LOB.truncate` | دالة |
| `دم_بيثون_LOB_حجم` | `dmPython.LOB.size` | دالة |
| `دم_بيثون_LONG_بيناري` | `dmPython.LONG_BINARY` | دالة |
| `دم_بيثون_LONG_نص` | `dmPython.LONG_STRING` | دالة |
| `دم_بيثون_REAL` | `dmPython.REAL` | دالة |
| `دم_بيثون_ROWID` | `dmPython.ROWID` | دالة |
| `دم_بيثون_TIME` | `dmPython.TIME` | دالة |
| `دم_بيثون_TIME_WITH_تيميزون` | `dmPython.TIME_WITH_TIMEZONE` | دالة |
| `دم_بيثون_YEAR_MONTH_ينتيرفال` | `dmPython.YEAR_MONTH_INTERVAL` | دالة |
| `دم_بيثون_بروجرامينج_خطأ` | `dmPython.ProgrammingError` | دالة |
| `دم_بيثون_بولين` | `dmPython.BOOLEAN` | دالة |
| `دم_بيثون_بيانات_خطأ` | `dmPython.DataError` | دالة |
| `دم_بيثون_بيجينت` | `dmPython.BIGINT` | دالة |
| `دم_بيثون_بيناري` | `dmPython.BINARY` | دالة |
| `دم_بيثون_تاريخ_فروم_تيكس` | `dmPython.DateFromTicks` | دالة |
| `دم_بيثون_تيميستامب` | `dmPython.TIMESTAMP` | دالة |
| `دم_بيثون_تيميستامب_WITH_تيميزون` | `dmPython.TIMESTAMP_WITH_TIMEZONE` | دالة |
| `دم_بيثون_تيميستامب_فروم_تيكس` | `dmPython.TimestampFromTicks` | دالة |
| `دم_بيثون_خطأ` | `dmPython.Error` | دالة |
| `دم_بيثون_داتاباس_خطأ` | `dmPython.DatabaseError` | دالة |
| `دم_بيثون_داوبل` | `dmPython.DOUBLE` | دالة |
| `دم_بيثون_دم_خطأ` | `dmPython.DmError` | دالة |
| `دم_بيثون_ديسيمال` | `dmPython.DECIMAL` | دالة |
| `دم_بيثون_رقم` | `dmPython.NUMBER` | دالة |
| `دم_بيثون_كورسور` | `dmPython.CURSOR` | دالة |
| `دم_بيثون_كورسور_جيتفالوي` | `dmPython.CURSOR.getvalue` | دالة |
| `دم_بيثون_كونيكتيون` | `dmPython.Connection` | دالة |
| `دم_بيثون_كونيكتيون_أغلق` | `dmPython.Connection.close` | دالة |
| `دم_بيثون_كونيكتيون_بينج` | `dmPython.Connection.ping` | دالة |
| `دم_بيثون_كونيكتيون_ديبوج` | `dmPython.Connection.debug` | دالة |
| `دم_بيثون_كونيكتيون_ديسكونيكت` | `dmPython.Connection.disconnect` | دالة |
| `دم_بيثون_كونيكتيون_رولباك` | `dmPython.Connection.rollback` | دالة |
| `دم_بيثون_كونيكتيون_شوتدون` | `dmPython.Connection.shutdown` | دالة |
| `دم_بيثون_كونيكتيون_كورسور` | `dmPython.Connection.cursor` | دالة |
| `دم_بيثون_كونيكتيون_كوميت` | `dmPython.Connection.commit` | دالة |
| `دم_بيثون_كونيكتيون_يكسبلين` | `dmPython.Connection.explain` | دالة |
| `دم_بيثون_نص` | `dmPython.STRING` | دالة |
| `دم_بيثون_نص_فروم_بايتات` | `dmPython.StringFromBytes` | دالة |
| `دم_بيثون_نوت_سوبورتيد_خطأ` | `dmPython.NotSupportedError` | دالة |
| `دم_بيثون_وارنينج` | `dmPython.Warning` | دالة |
| `دم_بيثون_وبجيكتفار` | `dmPython.OBJECTVAR` | دالة |
| `دم_بيثون_وبيراتيونال_خطأ` | `dmPython.OperationalError` | دالة |
| `دم_بيثون_وقت_فروم_تيكس` | `dmPython.TimeFromTicks` | دالة |
| `دم_بيثون_ينتيجريتي_خطأ` | `dmPython.IntegrityError` | دالة |
| `دم_بيثون_ينتيرفاك_خطأ` | `dmPython.InterfaceError` | دالة |
| `دم_بيثون_ينتيرفال` | `dmPython.INTERVAL` | دالة |
| `دم_بيثون_ينتيرنال_خطأ` | `dmPython.InternalError` | دالة |
| `دم_بيثون_DEBUG_CLOSE` | `dmPython.DEBUG_CLOSE` | ثابت |
| `دم_بيثون_DEBUG_OPEN` | `dmPython.DEBUG_OPEN` | ثابت |
| `دم_بيثون_DEBUG_سويتش` | `dmPython.DEBUG_SWITCH` | ثابت |
| `دم_بيثون_DEBUG_سيمبل` | `dmPython.DEBUG_SIMPLE` | ثابت |
| `دم_بيثون_DSQL_CB_CLOSE` | `dmPython.DSQL_CB_CLOSE` | ثابت |
| `دم_بيثون_DSQL_CB_بريسيرف` | `dmPython.DSQL_CB_PRESERVE` | ثابت |
| `دم_بيثون_DSQL_FALSE` | `dmPython.DSQL_FALSE` | ثابت |
| `دم_بيثون_DSQL_MODE_READ_ONLY` | `dmPython.DSQL_MODE_READ_ONLY` | ثابت |
| `دم_بيثون_DSQL_MODE_READ_WRITE` | `dmPython.DSQL_MODE_READ_WRITE` | ثابت |
| `دم_بيثون_DSQL_MPP_LOGIN_LOCAL` | `dmPython.DSQL_MPP_LOGIN_LOCAL` | ثابت |
| `دم_بيثون_DSQL_MPP_LOGIN_جلوبال` | `dmPython.DSQL_MPP_LOGIN_GLOBAL` | ثابت |
| `دم_بيثون_DSQL_TRUE` | `dmPython.DSQL_TRUE` | ثابت |
| `دم_بيثون_DSQL_TRX_اكتيف` | `dmPython.DSQL_TRX_ACTIVE` | ثابت |
| `دم_بيثون_DSQL_TRX_كومبليت` | `dmPython.DSQL_TRX_COMPLETE` | ثابت |
| `دم_بيثون_DSQL_اوتوكوميت_OFF` | `dmPython.DSQL_AUTOCOMMIT_OFF` | ثابت |
| `دم_بيثون_DSQL_اوتوكوميت_ON` | `dmPython.DSQL_AUTOCOMMIT_ON` | ثابت |
| `دم_بيثون_DSQL_روسيبارات_OFF` | `dmPython.DSQL_RWSEPARATE_OFF` | ثابت |
| `دم_بيثون_DSQL_روسيبارات_ON` | `dmPython.DSQL_RWSEPARATE_ON` | ثابت |
| `دم_بيثون_ISO_LEVEL_READ_افتراضي` | `dmPython.ISO_LEVEL_READ_DEFAULT` | ثابت |
| `دم_بيثون_ISO_LEVEL_READ_كوميتيد` | `dmPython.ISO_LEVEL_READ_COMMITTED` | ثابت |
| `دم_بيثون_ISO_LEVEL_READ_ونكوميتيد` | `dmPython.ISO_LEVEL_READ_UNCOMMITTED` | ثابت |
| `دم_بيثون_ISO_LEVEL_ريبيتابل_READ` | `dmPython.ISO_LEVEL_REPEATABLE_READ` | ثابت |
| `دم_بيثون_ISO_LEVEL_سيرياليزابل` | `dmPython.ISO_LEVEL_SERIALIZABLE` | ثابت |
| `دم_بيثون_PG_BIG5` | `dmPython.PG_BIG5` | ثابت |
| `دم_بيثون_PG_EUC_JP` | `dmPython.PG_EUC_JP` | ثابت |
| `دم_بيثون_PG_EUC_KR` | `dmPython.PG_EUC_KR` | ثابت |
| `دم_بيثون_PG_GBK` | `dmPython.PG_GBK` | ثابت |
| `دم_بيثون_PG_ISO_8859_1` | `dmPython.PG_ISO_8859_1` | ثابت |
| `دم_بيثون_PG_ISO_8859_11` | `dmPython.PG_ISO_8859_11` | ثابت |
| `دم_بيثون_PG_ISO_8859_9` | `dmPython.PG_ISO_8859_9` | ثابت |
| `دم_بيثون_PG_KOI8R` | `dmPython.PG_KOI8R` | ثابت |
| `دم_بيثون_PG_SQL_ASCII` | `dmPython.PG_SQL_ASCII` | ثابت |
| `دم_بيثون_PG_UTF8` | `dmPython.PG_UTF8` | ثابت |
| `دم_بيثون_PG_جب18030` | `dmPython.PG_GB18030` | ثابت |
| `دم_بيثون_شوتدون_ABORT` | `dmPython.SHUTDOWN_ABORT` | ثابت |
| `دم_بيثون_شوتدون_افتراضي` | `dmPython.SHUTDOWN_DEFAULT` | ثابت |
| `دم_بيثون_شوتدون_ترانساكتيونال` | `dmPython.SHUTDOWN_TRANSACTIONAL` | ثابت |
| `دم_بيثون_شوتدون_نورمال` | `dmPython.SHUTDOWN_NORMAL` | ثابت |
| `دم_بيثون_شوتدون_يميديات` | `dmPython.SHUTDOWN_IMMEDIATE` | ثابت |
| `دم_بيثون_لانجواج_CN` | `dmPython.LANGUAGE_CN` | ثابت |
| `دم_بيثون_لانجواج_CNT_HK` | `dmPython.LANGUAGE_CNT_HK` | ثابت |
| `دم_بيثون_لانجواج_EN` | `dmPython.LANGUAGE_EN` | ثابت |
