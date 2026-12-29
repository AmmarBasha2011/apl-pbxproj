Last updated: 2026-12-07

# مكتبة pbxproj للغة APL

مكتبة pbxproj للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pbxproj`.

## التثبيت

```
عمار مكتبة تحميل pbxproj
```

أو من داخل مشروعك:

```apl
استورد pbxproj
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pbxproj`، فلازم تكون متسطبة:

```
pip install pbxproj
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 23، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بكسبروج_PBX_روت_وبجيكت_روت_وبجيكت` | `pbxproj.PBXRootObject.rootObject` | دالة |
| `بكسبروج_PBX_مفتاح_PBX_مفتاح` | `pbxproj.PBXKey.PBXKey` | دالة |
| `بكسبروج_PBX_مفتاح_PBX_مفتاح_جلب_بارينت` | `pbxproj.PBXKey.PBXKey.get_parent` | دالة |
| `بكسبروج_PBX_وبجيكتس_وبجيكتس` | `pbxproj.PBXObjects.objects` | دالة |
| `بكسبروج_PBX_وبجيكتس_وبجيكتس_بارس` | `pbxproj.PBXObjects.objects.parse` | دالة |
| `بكسبروج_PBX_وبجيكتس_وبجيكتس_جلب_بروجيكت_كونفيجوراتيونس` | `pbxproj.PBXObjects.objects.get_project_configurations` | دالة |
| `بكسبروج_PBX_وبجيكتس_وبجيكتس_جلب_بويلدفاسيس_عند_تارجيت` | `pbxproj.PBXObjects.objects.get_buildphases_on_target` | دالة |
| `بكسبروج_PBX_وبجيكتس_وبجيكتس_جلب_تارجيتس` | `pbxproj.PBXObjects.objects.get_targets` | دالة |
| `بكسبروج_PBX_وبجيكتس_وبجيكتس_جلب_سيكتيونس` | `pbxproj.PBXObjects.objects.get_sections` | دالة |
| `بكسبروج_PBX_وبجيكتس_وبجيكتس_جلب_كونفيجوراتيونس_عند_تارجيتس` | `pbxproj.PBXObjects.objects.get_configurations_on_targets` | دالة |
| `بكسبروج_PBX_وبجيكتس_وبجيكتس_جلب_مفاتيح` | `pbxproj.PBXObjects.objects.get_keys` | دالة |
| `بكسبروج_PBX_وبجيكتس_وبجيكتس_جلب_وبجيكتس_ين_سيكتيون` | `pbxproj.PBXObjects.objects.get_objects_in_section` | دالة |
| `بكسبروج_بكسكلي_افتح_بروجيكت` | `pbxproj.pbxcli.open_project` | دالة |
| `بكسبروج_بكسكلي_باكوب_بروجيكت` | `pbxproj.pbxcli.backup_project` | دالة |
| `بكسبروج_بكسكلي_بكسبروج_شو_يكسيكوت` | `pbxproj.pbxcli.pbxproj_show.execute` | دالة |
| `بكسبروج_بكسكلي_بكسبروج_علم_مين` | `pbxproj.pbxcli.pbxproj_flag.main` | دالة |
| `بكسبروج_بكسكلي_بكسبروج_علم_يكسيكوت` | `pbxproj.pbxcli.pbxproj_flag.execute` | دالة |
| `بكسبروج_بكسكلي_بكسبروج_فولدير_مين` | `pbxproj.pbxcli.pbxproj_folder.main` | دالة |
| `بكسبروج_بكسكلي_بكسبروج_فولدير_يكسيكوت` | `pbxproj.pbxcli.pbxproj_folder.execute` | دالة |
| `بكسبروج_بكسكلي_بكسبروج_ملف_مين` | `pbxproj.pbxcli.pbxproj_file.main` | دالة |
| `بكسبروج_بكسكلي_بكسبروج_ملف_يكسيكوت` | `pbxproj.pbxcli.pbxproj_file.execute` | دالة |
| `بكسبروج_بكسكلي_ريسولف_باكوب` | `pbxproj.pbxcli.resolve_backup` | دالة |
| `بكسبروج_بكسكلي_كوماند_بارسير` | `pbxproj.pbxcli.command_parser` | دالة |
| `بكسبروج_بكسكلي_PATH_بلاسيهولدير` | `pbxproj.pbxcli.PATH_PLACEHOLDER` | ثابت |
| `بكسبروج_بكسكلي_بروجيكت_بلاسيهولدير` | `pbxproj.pbxcli.PROJECT_PLACEHOLDER` | ثابت |
