"""مولّد تلقائياً — مكتبة mo_dots لـ APL.

مكتبة mo_dots للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mo_dots، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MO_DOTS_FUNCS = {
    "مو_دوتس_اضمم": "mo_dots.zip",
    "مو_دوتس_تسجيل_بور_لوجير": "mo_dots.logging.PoorLogger",
    "مو_دوتس_تسجيل_بور_لوجير_خطأ": "mo_dots.logging.PoorLogger.error",
    "مو_دوتس_تسجيل_بور_لوجير_معلومات": "mo_dots.logging.PoorLogger.info",
    "مو_دوتس_تسجيل_بور_لوجير_وارنينج": "mo_dots.logging.PoorLogger.warning",
    "مو_دوتس_تسجيل_جلب_لوجير": "mo_dots.logging.get_logger",
    "مو_دوتس_تسجيل_فيل": "mo_dots.logging.fill",
    "مو_دوتس_توبليوراب": "mo_dots.tuplewrap",
    "مو_دوتس_جلب_اتر": "mo_dots.get_attr",
    "مو_دوتس_داتاس_بيانات": "mo_dots.datas.Data",
    "مو_دوتس_داتاس_بيانات_اسحب": "mo_dots.datas.Data.pop",
    "مو_دوتس_داتاس_بيانات_امسح": "mo_dots.datas.Data.clear",
    "مو_دوتس_داتاس_بيانات_انسخ": "mo_dots.datas.Data.copy",
    "مو_دوتس_داتاس_بيانات_ضبط_افتراضي": "mo_dots.datas.Data.setdefault",
    "مو_دوتس_داتاس_بيانات_قيم": "mo_dots.datas.Data.values",
    "مو_دوتس_داتاس_بيانات_ليفيس": "mo_dots.datas.Data.leaves",
    "مو_دوتس_داتاس_بيانات_مفاتيح": "mo_dots.datas.Data.keys",
    "مو_دوتس_داتاس_ليفيس": "mo_dots.datas.leaves",
    "مو_دوتس_داتاس_ليفيس_إلى_بيانات": "mo_dots.datas.leaves_to_data",
    "مو_دوتس_داتاس_هاش_قيمة": "mo_dots.datas.hash_value",
    "مو_دوتس_ضبط_اتر": "mo_dots.set_attr",
    "مو_دوتس_ضبط_افتراضي": "mo_dots.set_default",
    "مو_دوتس_فرومكيس": "mo_dots.fromkeys",
    "مو_دوتس_فيلدس_اربط_فيلد": "mo_dots.fields.join_field",
    "مو_دوتس_فيلدس_ذيل_فيلد": "mo_dots.fields.tail_field",
    "مو_دوتس_فيلدس_ريلاتيف_فيلد": "mo_dots.fields.relative_field",
    "مو_دوتس_فيلدس_ستارتسويث_فيلد": "mo_dots.fields.startswith_field",
    "مو_دوتس_فيلدس_قسّم_فيلد": "mo_dots.fields.split_field",
    "مو_دوتس_فيلدس_كونكات_فيلد": "mo_dots.fields.concat_field",
    "مو_دوتس_فيلدس_ليتيرال_فيلد": "mo_dots.fields.literal_field",
    "مو_دوتس_فيلدس_ونليتيرال_فيلد": "mo_dots.fields.unliteral_field",
    "مو_دوتس_فيلدس_يندسويث_فيلد": "mo_dots.fields.endswith_field",
    "مو_دوتس_كوليسك": "mo_dots.coalesce",
    "مو_دوتس_ليستس_آخر": "mo_dots.lists.last",
    "مو_دوتس_ليستس_فلات_قائمة": "mo_dots.lists.FlatList",
    "مو_دوتس_ليستس_فلات_قائمة_آخر": "mo_dots.lists.FlatList.last",
    "مو_دوتس_ليستس_فلات_قائمة_ألحق": "mo_dots.lists.FlatList.append",
    "مو_دوتس_ليستس_فلات_قائمة_إلى_قائمة": "mo_dots.lists.FlatList.to_list",
    "مو_دوتس_ليستس_فلات_قائمة_احذف": "mo_dots.lists.FlatList.remove",
    "مو_دوتس_ليستس_فلات_قائمة_اسحب": "mo_dots.lists.FlatList.pop",
    "مو_دوتس_ليستس_فلات_قائمة_امسح": "mo_dots.lists.FlatList.clear",
    "مو_دوتس_ليستس_فلات_قائمة_انسخ": "mo_dots.lists.FlatList.copy",
    "مو_دوتس_ليستس_فلات_قائمة_حد": "mo_dots.lists.FlatList.limit",
    "مو_دوتس_ليستس_فلات_قائمة_سيليكت": "mo_dots.lists.FlatList.select",
    "مو_دوتس_ليستس_فلات_قائمة_صفّي": "mo_dots.lists.FlatList.filter",
    "مو_دوتس_ليستس_فلات_قائمة_طبّق": "mo_dots.lists.FlatList.map",
    "مو_دوتس_ليستس_فلات_قائمة_مدّد": "mo_dots.lists.FlatList.extend",
    "مو_دوتس_ليستس_فلات_قائمة_نوت_يسار": "mo_dots.lists.FlatList.not_left",
    "مو_دوتس_ليستس_فلات_قائمة_نوت_يمين": "mo_dots.lists.FlatList.not_right",
    "مو_دوتس_ليستس_فلات_قائمة_يسار": "mo_dots.lists.FlatList.left",
    "مو_دوتس_ليستس_فلات_قائمة_يمين": "mo_dots.lists.FlatList.right",
    "مو_دوتس_ليستوراب": "mo_dots.listwrap",
    "مو_دوتس_ميسينج": "mo_dots.missing",
    "مو_دوتس_نونيس_نول_نوع": "mo_dots.nones.NullType",
    "مو_دوتس_نونيس_نول_نوع_اسحب": "mo_dots.nones.NullType.pop",
    "مو_دوتس_نونيس_نول_نوع_عناصر": "mo_dots.nones.NullType.items",
    "مو_دوتس_نونيس_نول_نوع_مفاتيح": "mo_dots.nones.NullType.keys",
    "مو_دوتس_وبجيكتس_بيانات_كلاس": "mo_dots.objects.DataClass",
    "مو_دوتس_وبجيكتس_بيانات_وبجيكت": "mo_dots.objects.DataObject",
    "مو_دوتس_وبجيكتس_بيانات_وبجيكت_جلب": "mo_dots.objects.DataObject.get",
    "مو_دوتس_وبجيكتس_بيانات_وبجيكت_عناصر": "mo_dots.objects.DataObject.items",
    "مو_دوتس_وبجيكتس_بيانات_وبجيكت_مفاتيح": "mo_dots.objects.DataObject.keys",
    "مو_دوتس_وبجيكتس_جلب_مفاتيح": "mo_dots.objects.get_keys",
    "مو_دوتس_وبجيكتس_وبجيكت_إلى_بيانات": "mo_dots.objects.object_to_data",
    "مو_دوتس_وتيلس_أضف_بيانات_نوع": "mo_dots.utils.add_data_type",
    "مو_دوتس_وتيلس_جلب_مودول": "mo_dots.utils.get_module",
    "مو_دوتس_وتيلس_ذاكرة_مؤقتة": "mo_dots.utils.cache",
    "مو_دوتس_وتيلس_ريجيستير_بريميتيف": "mo_dots.utils.register_primitive",
    "مو_دوتس_وتيلس_ريجيستير_بيانات": "mo_dots.utils.register_data",
    "مو_دوتس_وتيلس_ريجيستير_تسلسل": "mo_dots.utils.register_sequence",
    "مو_دوتس_وتيلس_ريجيستير_عرض": "mo_dots.utils.register_view",
    "مو_دوتس_وتيلس_ريجيستير_قائمة": "mo_dots.utils.register_list",
    "مو_دوتس_وتيلس_ريجيستير_كثير": "mo_dots.utils.register_many",
    "مو_دوتس_وتيلس_ريجيستير_نوع": "mo_dots.utils.register_type",
    "مو_دوتس_وتيلس_ريجيستير_نول_نوع": "mo_dots.utils.register_null_type",
    "مو_دوتس_وتيلس_ريفريش_أنواع": "mo_dots.utils.refresh_types",
    "مو_دوتس_وتيلس_عند_بيانات_نوع_تشانج": "mo_dots.utils.on_data_type_change",
    "مو_دوتس_وتيلس_عند_نول_نوع_تشانج": "mo_dots.utils.on_null_type_change",
    "مو_دوتس_وتيلس_هل_بريميتيف": "mo_dots.utils.is_primitive",
    "مو_دوتس_وتيلس_هل_بيانات": "mo_dots.utils.is_data",
    "مو_دوتس_وتيلس_هل_تسلسل": "mo_dots.utils.is_sequence",
    "مو_دوتس_وتيلس_هل_فينيت": "mo_dots.utils.is_finite",
    "مو_دوتس_وتيلس_هل_قائمة": "mo_dots.utils.is_list",
    "مو_دوتس_وتيلس_هل_كثير": "mo_dots.utils.is_many",
    "مو_دوتس_وتيلس_هل_كنون_بيانات_نوع": "mo_dots.utils.is_known_data_type",
    "مو_دوتس_وتيلس_هل_كونتينير": "mo_dots.utils.is_container",
    "مو_دوتس_وتيلس_يكسيستس": "mo_dots.utils.exists",
    "مو_دوتس_ونورابليست": "mo_dots.unwraplist",
    "مو_دوتس_ينفيرس": "mo_dots.inverse",
}

MO_DOTS_CONSTS = {
    "مو_دوتس_CLASS": "mo_dots.CLASS",
    "مو_دوتس_DEBUG": "mo_dots.DEBUG",
    "مو_دوتس_KEY": "mo_dots.KEY",
    "مو_دوتس_PATH_NOT_FOUND": "mo_dots.PATH_NOT_FOUND",
    "مو_دوتس_SLOT": "mo_dots.SLOT",
    "مو_دوتس_امبيجواوس_PATH_FOUND": "mo_dots.AMBIGUOUS_PATH_FOUND",
    "مو_دوتس_داتاس_CLASS": "mo_dots.datas.CLASS",
    "مو_دوتس_داتاس_DEBUG": "mo_dots.datas.DEBUG",
    "مو_دوتس_داتاس_KEY": "mo_dots.datas.KEY",
    "مو_دوتس_داتاس_SLOT": "mo_dots.datas.SLOT",
    "مو_دوتس_ليستس_CLASS": "mo_dots.lists.CLASS",
    "مو_دوتس_ليستس_SLOT": "mo_dots.lists.SLOT",
    "مو_دوتس_نونيس_CLASS": "mo_dots.nones.CLASS",
    "مو_دوتس_نونيس_KEY": "mo_dots.nones.KEY",
    "مو_دوتس_نونيس_SLOT": "mo_dots.nones.SLOT",
    "مو_دوتس_وبجيكتس_CLASS": "mo_dots.objects.CLASS",
    "مو_دوتس_وبجيكتس_SLOT": "mo_dots.objects.SLOT",
    "مو_دوتس_وتيلس_CLASS": "mo_dots.utils.CLASS",
    "مو_دوتس_وتيلس_KEY": "mo_dots.utils.KEY",
    "مو_دوتس_وتيلس_SLOT": "mo_dots.utils.SLOT",
}

IMPORT_MODULES = ['mo_dots', 'mo_dots.datas', 'mo_dots.fields', 'mo_dots.lists', 'mo_dots.logging', 'mo_dots.nones', 'mo_dots.objects', 'mo_dots.utils']
IMPORT_CHECK = r"(?<![\w.])(?:mo_dots)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MO_DOTS_HELP = [
    "# mo_dots - مكتبة mo_dots للغة APL",
]

_MO_DOTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mo_dots_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MO_DOTS_CONSTS:
        return MO_DOTS_CONSTS[word]
    if word in MO_DOTS_FUNCS:
        return MO_DOTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MO_DOTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MO_DOTS_TOKEN.sub(_mo_dots_replace, text)
