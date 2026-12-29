Last updated: 2026-12-05

# مكتبة blosc للغة APL

مكتبة blosc للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `blosc`.

## التثبيت

```
عمار مكتبة تحميل blosc
```

أو من داخل مشروعك:

```apl
استورد blosc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `blosc`، فلازم تكون متسطبة:

```
pip install blosc
```

## الكلمات اللي بتضيفها

**61 عنصراً عربياً** (الدوال: 40، الثوابت: 21).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بلوسك_بلوسك_يكستينسيون_اسم_إلى_كود` | `blosc.blosc_extension.name_to_code` | دالة |
| `بلوسك_بلوسك_يكستينسيون_جلب_بلوكسيز` | `blosc.blosc_extension.get_blocksize` | دالة |
| `بلوسك_بلوسك_يكستينسيون_جلب_كبوفير_سيزيس` | `blosc.blosc_extension.get_cbuffer_sizes` | دالة |
| `بلوسك_بلوسك_يكستينسيون_جلب_كليب` | `blosc.blosc_extension.get_clib` | دالة |
| `بلوسك_بلوسك_يكستينسيون_ديستروي` | `blosc.blosc_extension.destroy` | دالة |
| `بلوسك_بلوسك_يكستينسيون_ديكومبريس` | `blosc.blosc_extension.decompress` | دالة |
| `بلوسك_بلوسك_يكستينسيون_ديكومبريس_بتر` | `blosc.blosc_extension.decompress_ptr` | دالة |
| `بلوسك_بلوسك_يكستينسيون_ضبط_بلوكسيز` | `blosc.blosc_extension.set_blocksize` | دالة |
| `بلوسك_بلوسك_يكستينسيون_ضبط_ريليسيجيل` | `blosc.blosc_extension.set_releasegil` | دالة |
| `بلوسك_بلوسك_يكستينسيون_ضبط_نثريدس` | `blosc.blosc_extension.set_nthreads` | دالة |
| `بلوسك_بلوسك_يكستينسيون_فري_ريساورسيس` | `blosc.blosc_extension.free_resources` | دالة |
| `بلوسك_بلوسك_يكستينسيون_كبوفير_فاليدات` | `blosc.blosc_extension.cbuffer_validate` | دالة |
| `بلوسك_بلوسك_يكستينسيون_كليب_معلومات` | `blosc.blosc_extension.clib_info` | دالة |
| `بلوسك_بلوسك_يكستينسيون_كود_إلى_اسم` | `blosc.blosc_extension.code_to_name` | دالة |
| `بلوسك_بلوسك_يكستينسيون_كومبريس` | `blosc.blosc_extension.compress` | دالة |
| `بلوسك_بلوسك_يكستينسيون_كومبريس_بتر` | `blosc.blosc_extension.compress_ptr` | دالة |
| `بلوسك_بلوسك_يكستينسيون_كومبريسور_قائمة` | `blosc.blosc_extension.compressor_list` | دالة |
| `بلوسك_بلوسك_يكستينسيون_ينيت` | `blosc.blosc_extension.init` | دالة |
| `بلوسك_توبليفيل_اسم_إلى_كود` | `blosc.toplevel.name_to_code` | دالة |
| `بلوسك_توبليفيل_باك_اري` | `blosc.toplevel.pack_array` | دالة |
| `بلوسك_توبليفيل_برينت_فيرسيونس` | `blosc.toplevel.print_versions` | دالة |
| `بلوسك_توبليفيل_جلب_بلوكسيز` | `blosc.toplevel.get_blocksize` | دالة |
| `بلوسك_توبليفيل_جلب_كبوفير_سيزيس` | `blosc.toplevel.get_cbuffer_sizes` | دالة |
| `بلوسك_توبليفيل_جلب_كليب` | `blosc.toplevel.get_clib` | دالة |
| `بلوسك_توبليفيل_حمّل_تيستس` | `blosc.toplevel.load_tests` | دالة |
| `بلوسك_توبليفيل_ديتيكت_رقم_من_كوريس` | `blosc.toplevel.detect_number_of_cores` | دالة |
| `بلوسك_توبليفيل_ديكومبريس` | `blosc.toplevel.decompress` | دالة |
| `بلوسك_توبليفيل_ديكومبريس_بتر` | `blosc.toplevel.decompress_ptr` | دالة |
| `بلوسك_توبليفيل_ضبط_بلوكسيز` | `blosc.toplevel.set_blocksize` | دالة |
| `بلوسك_توبليفيل_ضبط_ريليسيجيل` | `blosc.toplevel.set_releasegil` | دالة |
| `بلوسك_توبليفيل_ضبط_نثريدس` | `blosc.toplevel.set_nthreads` | دالة |
| `بلوسك_توبليفيل_فري_ريساورسيس` | `blosc.toplevel.free_resources` | دالة |
| `بلوسك_توبليفيل_كبوفير_فاليدات` | `blosc.toplevel.cbuffer_validate` | دالة |
| `بلوسك_توبليفيل_كليب_معلومات` | `blosc.toplevel.clib_info` | دالة |
| `بلوسك_توبليفيل_كود_إلى_اسم` | `blosc.toplevel.code_to_name` | دالة |
| `بلوسك_توبليفيل_كومبريس` | `blosc.toplevel.compress` | دالة |
| `بلوسك_توبليفيل_كومبريس_بتر` | `blosc.toplevel.compress_ptr` | دالة |
| `بلوسك_توبليفيل_كومبريسور_قائمة` | `blosc.toplevel.compressor_list` | دالة |
| `بلوسك_توبليفيل_وس_ريليس_بريتي_اسم` | `blosc.toplevel.os_release_pretty_name` | دالة |
| `بلوسك_توبليفيل_ونباك_اري` | `blosc.toplevel.unpack_array` | دالة |
| `بلوسك_BLOSC_MAX_بوفيرسيز` | `blosc.BLOSC_MAX_BUFFERSIZE` | ثابت |
| `بلوسك_BLOSC_MAX_تيبيسيز` | `blosc.BLOSC_MAX_TYPESIZE` | ثابت |
| `بلوسك_BLOSC_MAX_ثريدس` | `blosc.BLOSC_MAX_THREADS` | ثابت |
| `بلوسك_BLOSC_فيرسيون_DATE` | `blosc.BLOSC_VERSION_DATE` | ثابت |
| `بلوسك_BLOSC_فيرسيون_نص` | `blosc.BLOSC_VERSION_STRING` | ثابت |
| `بلوسك_MAX_بوفيرسيز` | `blosc.MAX_BUFFERSIZE` | ثابت |
| `بلوسك_MAX_تيبيسيز` | `blosc.MAX_TYPESIZE` | ثابت |
| `بلوسك_MAX_ثريدس` | `blosc.MAX_THREADS` | ثابت |
| `بلوسك_بلوسك_يكستينسيون_BLOSC_MAX_بوفيرسيز` | `blosc.blosc_extension.BLOSC_MAX_BUFFERSIZE` | ثابت |
| `بلوسك_بلوسك_يكستينسيون_BLOSC_MAX_تيبيسيز` | `blosc.blosc_extension.BLOSC_MAX_TYPESIZE` | ثابت |
| `بلوسك_بلوسك_يكستينسيون_BLOSC_MAX_ثريدس` | `blosc.blosc_extension.BLOSC_MAX_THREADS` | ثابت |
| `بلوسك_بلوسك_يكستينسيون_BLOSC_بيتشوفل` | `blosc.blosc_extension.BLOSC_BITSHUFFLE` | ثابت |
| `بلوسك_بلوسك_يكستينسيون_BLOSC_شوفل` | `blosc.blosc_extension.BLOSC_SHUFFLE` | ثابت |
| `بلوسك_بلوسك_يكستينسيون_BLOSC_فيرسيون_DATE` | `blosc.blosc_extension.BLOSC_VERSION_DATE` | ثابت |
| `بلوسك_بلوسك_يكستينسيون_BLOSC_فيرسيون_نص` | `blosc.blosc_extension.BLOSC_VERSION_STRING` | ثابت |
| `بلوسك_بلوسك_يكستينسيون_BLOSC_نوشوفل` | `blosc.blosc_extension.BLOSC_NOSHUFFLE` | ثابت |
| `بلوسك_بيتشوفل` | `blosc.BITSHUFFLE` | ثابت |
| `بلوسك_شوفل` | `blosc.SHUFFLE` | ثابت |
| `بلوسك_فيرسيون_DATE` | `blosc.VERSION_DATE` | ثابت |
| `بلوسك_فيرسيون_نص` | `blosc.VERSION_STRING` | ثابت |
| `بلوسك_نوشوفل` | `blosc.NOSHUFFLE` | ثابت |
