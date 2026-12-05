"""مولّد تلقائياً — مكتبة vsdx لـ APL.

مكتبة vsdx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vsdx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VSDX_FUNCS = {
    "فسدكس_باجيس_باج": "vsdx.pages.Page",
    "فسدكس_باجيس_باج_أضف_كونيكت": "vsdx.pages.Page.add_connect",
    "فسدكس_باجيس_باج_ابلي_نص_كونتيكست": "vsdx.pages.Page.apply_text_context",
    "فسدكس_باجيس_باج_بوسيتيون": "vsdx.pages.PagePosition",
    "فسدكس_باجيس_باج_جد_ريبلاك": "vsdx.pages.Page.find_replace",
    "فسدكس_باجيس_باج_جد_شاب_حسب_اتر": "vsdx.pages.Page.find_shape_by_attr",
    "فسدكس_باجيس_باج_جد_شاب_حسب_بروبيرتي_لابيل": "vsdx.pages.Page.find_shape_by_property_label",
    "فسدكس_باجيس_باج_جد_شاب_حسب_بروبيرتي_لابيل_قيمة": "vsdx.pages.Page.find_shape_by_property_label_value",
    "فسدكس_باجيس_باج_جد_شاب_حسب_نص": "vsdx.pages.Page.find_shape_by_text",
    "فسدكس_باجيس_باج_جد_شاب_حسب_يد": "vsdx.pages.Page.find_shape_by_id",
    "فسدكس_باجيس_باج_جد_شابيس_حسب_بروبيرتي_لابيل": "vsdx.pages.Page.find_shapes_by_property_label",
    "فسدكس_باجيس_باج_جد_شابيس_حسب_بروبيرتي_لابيل_قيمة": "vsdx.pages.Page.find_shapes_by_property_label_value",
    "فسدكس_باجيس_باج_جد_شابيس_حسب_ريجيكس": "vsdx.pages.Page.find_shapes_by_regex",
    "فسدكس_باجيس_باج_جد_شابيس_حسب_نص": "vsdx.pages.Page.find_shapes_by_text",
    "فسدكس_باجيس_باج_جد_شابيس_ويث_سام_ماستير": "vsdx.pages.Page.find_shapes_with_same_master",
    "فسدكس_باجيس_باج_جلب_كونيكتس": "vsdx.pages.Page.get_connects",
    "فسدكس_باجيس_باج_جلب_كونيكتورس_بيتوين": "vsdx.pages.Page.get_connectors_between",
    "فسدكس_باجيس_باج_سوب_شابيس": "vsdx.pages.Page.sub_shapes",
    "فسدكس_باجيس_باج_ضبط_أقصى_يدس": "vsdx.pages.Page.set_max_ids",
    "فسدكس_باجيس_باج_ضبط_اسم": "vsdx.pages.Page.set_name",
    "فسدكس_بريتي_برينت_يليمينت": "vsdx.pretty_print_element",
    "فسدكس_جيوميتري_جيوميتري": "vsdx.geometry.Geometry",
    "فسدكس_جيوميتري_جيوميتري_بدء_بوس": "vsdx.geometry.Geometry.start_pos",
    "فسدكس_جيوميتري_جيوميتري_رو": "vsdx.geometry.GeometryRow",
    "فسدكس_جيوميتري_جيوميتري_رو_إنشاء_رو_كسمل": "vsdx.geometry.GeometryRow.create_row_xml",
    "فسدكس_جيوميتري_جيوميتري_سيل": "vsdx.geometry.GeometryCell",
    "فسدكس_جيوميتري_جيوميتري_سيل_إنشاء_سيل_كسمل": "vsdx.geometry.GeometryCell.create_cell_xml",
    "فسدكس_جيوميتري_جيوميتري_ضبط_سطر_إلى": "vsdx.geometry.Geometry.set_line_to",
    "فسدكس_جيوميتري_جيوميتري_ضبط_موف_إلى": "vsdx.geometry.Geometry.set_move_to",
    "فسدكس_جيوميتري_جيوميتري_موف": "vsdx.geometry.Geometry.move",
    "فسدكس_شابيس_إلى_عشري": "vsdx.shapes.to_float",
    "فسدكس_شابيس_بيانات_بروبيرتي": "vsdx.shapes.DataProperty",
    "فسدكس_شابيس_بيانات_بروبيرتي_احذف_اتريبوت": "vsdx.shapes.DataProperty.remove_attribute",
    "فسدكس_شابيس_بيانات_بروبيرتي_جلب_اتريبوت": "vsdx.shapes.DataProperty.get_attribute",
    "فسدكس_شابيس_بيانات_بروبيرتي_ضبط_اتريبوت": "vsdx.shapes.DataProperty.set_attribute",
    "فسدكس_شابيس_سيل": "vsdx.shapes.Cell",
    "فسدكس_شابيس_شاب": "vsdx.shapes.Shape",
    "فسدكس_شابيس_شاب_ألحق_شاب": "vsdx.shapes.Shape.append_shape",
    "فسدكس_شابيس_شاب_ابلي_نص_صفّي": "vsdx.shapes.Shape.apply_text_filter",
    "فسدكس_شابيس_شاب_احذف": "vsdx.shapes.Shape.remove",
    "فسدكس_شابيس_شاب_امسح_كل_نص_فروم_كسمل": "vsdx.shapes.Shape.clear_all_text_from_xml",
    "فسدكس_شابيس_شاب_انسخ": "vsdx.shapes.Shape.copy",
    "فسدكس_شابيس_شاب_جد_ريبلاك": "vsdx.shapes.Shape.find_replace",
    "فسدكس_شابيس_شاب_جد_شاب_حسب_اتر": "vsdx.shapes.Shape.find_shape_by_attr",
    "فسدكس_شابيس_شاب_جد_شاب_حسب_بروبيرتي_لابيل": "vsdx.shapes.Shape.find_shape_by_property_label",
    "فسدكس_شابيس_شاب_جد_شاب_حسب_بروبيرتي_لابيل_قيمة": "vsdx.shapes.Shape.find_shape_by_property_label_value",
    "فسدكس_شابيس_شاب_جد_شاب_حسب_نص": "vsdx.shapes.Shape.find_shape_by_text",
    "فسدكس_شابيس_شاب_جد_شاب_حسب_يد": "vsdx.shapes.Shape.find_shape_by_id",
    "فسدكس_شابيس_شاب_جد_شابيس_حسب_بروبيرتي_لابيل": "vsdx.shapes.Shape.find_shapes_by_property_label",
    "فسدكس_شابيس_شاب_جد_شابيس_حسب_بروبيرتي_لابيل_قيمة": "vsdx.shapes.Shape.find_shapes_by_property_label_value",
    "فسدكس_شابيس_شاب_جد_شابيس_حسب_ريجيكس": "vsdx.shapes.Shape.find_shapes_by_regex",
    "فسدكس_شابيس_شاب_جد_شابيس_حسب_ماستير": "vsdx.shapes.Shape.find_shapes_by_master",
    "فسدكس_شابيس_شاب_جد_شابيس_حسب_نص": "vsdx.shapes.Shape.find_shapes_by_text",
    "فسدكس_شابيس_شاب_جد_شابيس_حسب_يد": "vsdx.shapes.Shape.find_shapes_by_id",
    "فسدكس_شابيس_شاب_جلب_أقصى_يد": "vsdx.shapes.Shape.get_max_id",
    "فسدكس_شابيس_شاب_سوب_شابيس": "vsdx.shapes.Shape.sub_shapes",
    "فسدكس_شابيس_شاب_سيل_فورمولا": "vsdx.shapes.Shape.cell_formula",
    "فسدكس_شابيس_شاب_سيل_قيمة": "vsdx.shapes.Shape.cell_value",
    "فسدكس_شابيس_شاب_شاب_قيمة": "vsdx.shapes.Shape.shape_value",
    "فسدكس_شابيس_شاب_ضبط_بدء_اند_فينيش": "vsdx.shapes.Shape.set_start_and_finish",
    "فسدكس_شابيس_شاب_ضبط_سيل_فورمولا": "vsdx.shapes.Shape.set_cell_formula",
    "فسدكس_شابيس_شاب_ضبط_سيل_قيمة": "vsdx.shapes.Shape.set_cell_value",
    "فسدكس_شابيس_شاب_موف": "vsdx.shapes.Shape.move",
    "فسدكس_فسدكسديف_فيسيو_ملف_ديف": "vsdx.vsdxdiff.VisioFileDiff",
    "فسدكس_فسدكسديف_فيسيو_ملف_ديف_اديد_ميمبيرس": "vsdx.vsdxdiff.VisioFileDiff.added_members",
    "فسدكس_فسدكسديف_فيسيو_ملف_ديف_بريك_كسمل_ينتو_أسطر": "vsdx.vsdxdiff.VisioFileDiff.break_xml_into_lines",
    "فسدكس_فسدكسديف_فيسيو_ملف_ديف_بريك_كل_كسمل_ينتو_أسطر": "vsdx.vsdxdiff.VisioFileDiff.break_all_xml_into_lines",
    "فسدكس_فسدكسديف_فيسيو_ملف_ديف_جلب_ملف_ديفس": "vsdx.vsdxdiff.VisioFileDiff.get_file_diffs",
    "فسدكس_فسدكسديف_فيسيو_ملف_ديف_ريموفيد_ميمبيرس": "vsdx.vsdxdiff.VisioFileDiff.removed_members",
    "فسدكس_فسدكسديف_فيسيو_ملف_ديف_كومبار_ميمبيرس": "vsdx.vsdxdiff.VisioFileDiff.compare_members",
    "فسدكس_فسدكسديف_فيسيو_ملف_ديف_كومون_ميمبيرس": "vsdx.vsdxdiff.VisioFileDiff.common_members",
    "فسدكس_فسدكسديف_فيسيو_ملف_ديف_يكستراكت_ملف_بيانات": "vsdx.vsdxdiff.VisioFileDiff.extract_file_data",
    "فسدكس_فسدكسفيل_فيسيو_ملف": "vsdx.vsdxfile.VisioFile",
    "فسدكس_فسدكسفيل_فيسيو_ملف_أدرج_شاب": "vsdx.vsdxfile.VisioFile.insert_shape",
    "فسدكس_فسدكسفيل_فيسيو_ملف_أضف_باج": "vsdx.vsdxfile.VisioFile.add_page",
    "فسدكس_فسدكسفيل_فيسيو_ملف_أضف_باج_عند": "vsdx.vsdxfile.VisioFile.add_page_at",
    "فسدكس_فسدكسفيل_فيسيو_ملف_أغلق_فسدكس": "vsdx.vsdxfile.VisioFile.close_vsdx",
    "فسدكس_فسدكسفيل_فيسيو_ملف_ابلي_نص_كونتيكست": "vsdx.vsdxfile.VisioFile.apply_text_context",
    "فسدكس_فسدكسفيل_فيسيو_ملف_احذف_باج_حسب_اسم": "vsdx.vsdxfile.VisioFile.remove_page_by_name",
    "فسدكس_فسدكسفيل_فيسيو_ملف_احذف_باج_حسب_فهرس": "vsdx.vsdxfile.VisioFile.remove_page_by_index",
    "فسدكس_فسدكسفيل_فيسيو_ملف_افتح_فسدكس_ملف": "vsdx.vsdxfile.VisioFile.open_vsdx_file",
    "فسدكس_فسدكسفيل_فيسيو_ملف_انسخ_باج": "vsdx.vsdxfile.VisioFile.copy_page",
    "فسدكس_فسدكسفيل_فيسيو_ملف_انسخ_شاب": "vsdx.vsdxfile.VisioFile.copy_shape",
    "فسدكس_فسدكسفيل_فيسيو_ملف_بريتي_برينت_يليمينت": "vsdx.vsdxfile.VisioFile.pretty_print_element",
    "فسدكس_فسدكسفيل_فيسيو_ملف_جلب_باج": "vsdx.vsdxfile.VisioFile.get_page",
    "فسدكس_فسدكسفيل_فيسيو_ملف_جلب_باج_حسب_اسم": "vsdx.vsdxfile.VisioFile.get_page_by_name",
    "فسدكس_فسدكسفيل_فيسيو_ملف_جلب_باج_ناميس": "vsdx.vsdxfile.VisioFile.get_page_names",
    "فسدكس_فسدكسفيل_فيسيو_ملف_جلب_سوب_شابيس": "vsdx.vsdxfile.VisioFile.get_sub_shapes",
    "فسدكس_فسدكسفيل_فيسيو_ملف_جلب_شاب_لوكاتيون": "vsdx.vsdxfile.VisioFile.get_shape_location",
    "فسدكس_فسدكسفيل_فيسيو_ملف_جلب_شاب_نص": "vsdx.vsdxfile.VisioFile.get_shape_text",
    "فسدكس_فسدكسفيل_فيسيو_ملف_جلب_شاب_يد": "vsdx.vsdxfile.VisioFile.get_shape_id",
    "فسدكس_فسدكسفيل_فيسيو_ملف_جلب_ماستير_باج_حسب_يد": "vsdx.vsdxfile.VisioFile.get_master_page_by_id",
    "فسدكس_فسدكسفيل_فيسيو_ملف_جينجا_إنشاء_فور_لوب_يف": "vsdx.vsdxfile.VisioFile.jinja_create_for_loop_if",
    "فسدكس_فسدكسفيل_فيسيو_ملف_جينجا_باج_شويف": "vsdx.vsdxfile.VisioFile.jinja_page_showif",
    "فسدكس_فسدكسفيل_فيسيو_ملف_جينجا_ريندير_شاب": "vsdx.vsdxfile.VisioFile.jinja_render_shape",
    "فسدكس_فسدكسفيل_فيسيو_ملف_جينجا_ريندير_فسدكس": "vsdx.vsdxfile.VisioFile.jinja_render_vsdx",
    "فسدكس_فسدكسفيل_فيسيو_ملف_جينجا_ضبط_سيلفس": "vsdx.vsdxfile.VisioFile.jinja_set_selfs",
    "فسدكس_فسدكسفيل_فيسيو_ملف_حدّث_يدس": "vsdx.vsdxfile.VisioFile.update_ids",
    "فسدكس_فسدكسفيل_فيسيو_ملف_حمّل_باجيس": "vsdx.vsdxfile.VisioFile.load_pages",
    "فسدكس_فسدكسفيل_فيسيو_ملف_حمّل_ماستير_باجيس": "vsdx.vsdxfile.VisioFile.load_master_pages",
    "فسدكس_فسدكسفيل_فيسيو_ملف_دوكومينت_ريلس": "vsdx.vsdxfile.VisioFile.document_rels",
    "فسدكس_فسدكسفيل_فيسيو_ملف_ساف_فسدكس": "vsdx.vsdxfile.VisioFile.save_vsdx",
    "فسدكس_فسدكسفيل_فيسيو_ملف_ضبط_جديد_يد": "vsdx.vsdxfile.VisioFile.set_new_id",
    "فسدكس_فسدكسفيل_فيسيو_ملف_ضبط_شاب_لوكاتيون": "vsdx.vsdxfile.VisioFile.set_shape_location",
    "فسدكس_فسدكسفيل_فيسيو_ملف_ضبط_شاب_نص": "vsdx.vsdxfile.VisioFile.set_shape_text",
    "فسدكس_فسدكسفيل_فيسيو_ملف_نوت_افتح": "vsdx.vsdxfile.VisioFileNotOpen",
    "فسدكس_فسدكسفيل_فيسيو_ملف_ونيسكاب_جينجا_ستاتيمينتس": "vsdx.vsdxfile.VisioFile.unescape_jinja_statements",
    "فسدكس_فسدكسفيل_فيسيو_ملف_ينكريمينت_سوب_شاب_يدس": "vsdx.vsdxfile.VisioFile.increment_sub_shape_ids",
    "فسدكس_فسدكسفيل_فيسيو_ملف_ينكريمينت_شاب_يدس": "vsdx.vsdxfile.VisioFile.increment_shape_ids",
    "فسدكس_فسدكسفيل_كسمل_إلى_ملف": "vsdx.vsdxfile.xml_to_file",
    "فسدكس_فسدكسفيل_ملف_إلى_كسمل": "vsdx.vsdxfile.file_to_xml",
    "فسدكس_فورمولاي_انجل": "vsdx.formulae.angle",
    "فسدكس_فورمولاي_دياج_ويدث": "vsdx.formulae.diag_width",
    "فسدكس_فورمولاي_سينتير_كس": "vsdx.formulae.center_x",
    "فسدكس_فورمولاي_سينتير_ي": "vsdx.formulae.center_y",
    "فسدكس_فورمولاي_كالك_قيمة": "vsdx.formulae.calc_value",
    "فسدكس_فورمولاي_ميدل_كس": "vsdx.formulae.middle_x",
    "فسدكس_فورمولاي_ميدل_ي": "vsdx.formulae.middle_y",
    "فسدكس_فورمولاي_هيغت": "vsdx.formulae.height",
    "فسدكس_فورمولاي_ويدث": "vsdx.formulae.width",
    "فسدكس_فورمولاي_ويدث_كس_0": "vsdx.formulae.width_x_0",
    "فسدكس_فورمولاي_ويدث_كس_1": "vsdx.formulae.width_x_1",
    "فسدكس_كونيكتورس_كونيكت": "vsdx.connectors.Connect",
    "فسدكس_كونيكتورس_كونيكت_إنشاء": "vsdx.connectors.Connect.create",
    "فسدكس_ميديا_ميديا": "vsdx.media.Media",
}

VSDX_CONSTS = {
    "فسدكس_باجيس_TYPE_تشيكينج": "vsdx.pages.TYPE_CHECKING",
    "فسدكس_باجيس_باج_بوسيتيون_AFTER": "vsdx.pages.PagePosition.AFTER",
    "فسدكس_باجيس_باج_بوسيتيون_END": "vsdx.pages.PagePosition.END",
    "فسدكس_باجيس_باج_بوسيتيون_FIRST": "vsdx.pages.PagePosition.FIRST",
    "فسدكس_باجيس_باج_بوسيتيون_LAST": "vsdx.pages.PagePosition.LAST",
    "فسدكس_باجيس_باج_بوسيتيون_قبل": "vsdx.pages.PagePosition.BEFORE",
}

IMPORT_MODULES = ['vsdx', 'vsdx.connectors', 'vsdx.formulae', 'vsdx.geometry', 'vsdx.media', 'vsdx.pages', 'vsdx.shapes', 'vsdx.vsdxdiff', 'vsdx.vsdxfile']
IMPORT_CHECK = r"(?<![\w.])(?:vsdx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VSDX_HELP = [
    "# vsdx - مكتبة vsdx للغة APL",
]

_VSDX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vsdx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VSDX_CONSTS:
        return VSDX_CONSTS[word]
    if word in VSDX_FUNCS:
        return VSDX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VSDX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VSDX_TOKEN.sub(_vsdx_replace, text)
