"""مولّد تلقائياً — مكتبة pbxproj لـ APL.

مكتبة pbxproj للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pbxproj، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PBXPROJ_FUNCS = {
    "بكسبروج_PBX_روت_وبجيكت_روت_وبجيكت": "pbxproj.PBXRootObject.rootObject",
    "بكسبروج_PBX_مفتاح_PBX_مفتاح": "pbxproj.PBXKey.PBXKey",
    "بكسبروج_PBX_مفتاح_PBX_مفتاح_جلب_بارينت": "pbxproj.PBXKey.PBXKey.get_parent",
    "بكسبروج_PBX_وبجيكتس_وبجيكتس": "pbxproj.PBXObjects.objects",
    "بكسبروج_PBX_وبجيكتس_وبجيكتس_بارس": "pbxproj.PBXObjects.objects.parse",
    "بكسبروج_PBX_وبجيكتس_وبجيكتس_جلب_بروجيكت_كونفيجوراتيونس": "pbxproj.PBXObjects.objects.get_project_configurations",
    "بكسبروج_PBX_وبجيكتس_وبجيكتس_جلب_بويلدفاسيس_عند_تارجيت": "pbxproj.PBXObjects.objects.get_buildphases_on_target",
    "بكسبروج_PBX_وبجيكتس_وبجيكتس_جلب_تارجيتس": "pbxproj.PBXObjects.objects.get_targets",
    "بكسبروج_PBX_وبجيكتس_وبجيكتس_جلب_سيكتيونس": "pbxproj.PBXObjects.objects.get_sections",
    "بكسبروج_PBX_وبجيكتس_وبجيكتس_جلب_كونفيجوراتيونس_عند_تارجيتس": "pbxproj.PBXObjects.objects.get_configurations_on_targets",
    "بكسبروج_PBX_وبجيكتس_وبجيكتس_جلب_مفاتيح": "pbxproj.PBXObjects.objects.get_keys",
    "بكسبروج_PBX_وبجيكتس_وبجيكتس_جلب_وبجيكتس_ين_سيكتيون": "pbxproj.PBXObjects.objects.get_objects_in_section",
    "بكسبروج_بكسكلي_افتح_بروجيكت": "pbxproj.pbxcli.open_project",
    "بكسبروج_بكسكلي_باكوب_بروجيكت": "pbxproj.pbxcli.backup_project",
    "بكسبروج_بكسكلي_بكسبروج_شو_يكسيكوت": "pbxproj.pbxcli.pbxproj_show.execute",
    "بكسبروج_بكسكلي_بكسبروج_علم_مين": "pbxproj.pbxcli.pbxproj_flag.main",
    "بكسبروج_بكسكلي_بكسبروج_علم_يكسيكوت": "pbxproj.pbxcli.pbxproj_flag.execute",
    "بكسبروج_بكسكلي_بكسبروج_فولدير_مين": "pbxproj.pbxcli.pbxproj_folder.main",
    "بكسبروج_بكسكلي_بكسبروج_فولدير_يكسيكوت": "pbxproj.pbxcli.pbxproj_folder.execute",
    "بكسبروج_بكسكلي_بكسبروج_ملف_مين": "pbxproj.pbxcli.pbxproj_file.main",
    "بكسبروج_بكسكلي_بكسبروج_ملف_يكسيكوت": "pbxproj.pbxcli.pbxproj_file.execute",
    "بكسبروج_بكسكلي_ريسولف_باكوب": "pbxproj.pbxcli.resolve_backup",
    "بكسبروج_بكسكلي_كوماند_بارسير": "pbxproj.pbxcli.command_parser",
}

PBXPROJ_CONSTS = {
    "بكسبروج_بكسكلي_PATH_بلاسيهولدير": "pbxproj.pbxcli.PATH_PLACEHOLDER",
    "بكسبروج_بكسكلي_بروجيكت_بلاسيهولدير": "pbxproj.pbxcli.PROJECT_PLACEHOLDER",
}

IMPORT_MODULES = ['pbxproj', 'pbxproj.PBXGenericObject', 'pbxproj.PBXKey', 'pbxproj.PBXList', 'pbxproj.PBXObjects', 'pbxproj.PBXRootObject', 'pbxproj.XcodeProject', 'pbxproj.pbxcli', 'pbxproj.pbxcli.pbxproj_file', 'pbxproj.pbxcli.pbxproj_flag', 'pbxproj.pbxcli.pbxproj_folder', 'pbxproj.pbxcli.pbxproj_show', 'pbxproj.pbxextensions.ProjectFiles', 'pbxproj.pbxextensions.ProjectFlags', 'pbxproj.pbxextensions.ProjectGroups', 'pbxproj.pbxsections.PBXAggregateTarget', 'pbxproj.pbxsections.PBXBuildFile', 'pbxproj.pbxsections.PBXContainerItemProxy', 'pbxproj.pbxsections.PBXCopyFilesBuildPhase', 'pbxproj.pbxsections.PBXFileReference', 'pbxproj.pbxsections.PBXFileSystemSynchronizedRootGroup', 'pbxproj.pbxsections.PBXFrameworksBuildPhase', 'pbxproj.pbxsections.PBXGenericBuildPhase', 'pbxproj.pbxsections.PBXGenericTarget', 'pbxproj.pbxsections.PBXGroup', 'pbxproj.pbxsections.PBXHeadersBuildPhase', 'pbxproj.pbxsections.PBXLegacyTarget', 'pbxproj.pbxsections.PBXNativeTarget', 'pbxproj.pbxsections.PBXProject', 'pbxproj.pbxsections.PBXReferenceProxy', 'pbxproj.pbxsections.PBXResourcesBuildPhase', 'pbxproj.pbxsections.PBXShellScriptBuildPhase', 'pbxproj.pbxsections.PBXSourcesBuildPhase', 'pbxproj.pbxsections.PBXTargetDependency', 'pbxproj.pbxsections.XCBuildConfiguration', 'pbxproj.pbxsections.XCConfigurationList', 'pbxproj.pbxsections.XCLocalSwiftPackageReference', 'pbxproj.pbxsections.XCRemoteSwiftPackageReference', 'pbxproj.pbxsections.XCSwiftPackageProductDependency']
IMPORT_CHECK = r"(?<![\w.])(?:pbxproj)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PBXPROJ_HELP = [
    "# pbxproj - مكتبة pbxproj للغة APL",
]

_PBXPROJ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pbxproj_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PBXPROJ_CONSTS:
        return PBXPROJ_CONSTS[word]
    if word in PBXPROJ_FUNCS:
        return PBXPROJ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PBXPROJ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PBXPROJ_TOKEN.sub(_pbxproj_replace, text)
