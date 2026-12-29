Last updated: 2026-12-05

# مكتبة vsdx للغة APL

مكتبة vsdx للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `vsdx`.

## التثبيت

```
عمار مكتبة تحميل vsdx
```

أو من داخل مشروعك:

```apl
استورد vsdx
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `vsdx`، فلازم تكون متسطبة:

```
pip install vsdx
```

## الكلمات اللي بتضيفها

**131 عنصراً عربياً** (الدوال: 125، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فسدكس_باجيس_باج` | `vsdx.pages.Page` | دالة |
| `فسدكس_باجيس_باج_أضف_كونيكت` | `vsdx.pages.Page.add_connect` | دالة |
| `فسدكس_باجيس_باج_ابلي_نص_كونتيكست` | `vsdx.pages.Page.apply_text_context` | دالة |
| `فسدكس_باجيس_باج_بوسيتيون` | `vsdx.pages.PagePosition` | دالة |
| `فسدكس_باجيس_باج_جد_ريبلاك` | `vsdx.pages.Page.find_replace` | دالة |
| `فسدكس_باجيس_باج_جد_شاب_حسب_اتر` | `vsdx.pages.Page.find_shape_by_attr` | دالة |
| `فسدكس_باجيس_باج_جد_شاب_حسب_بروبيرتي_لابيل` | `vsdx.pages.Page.find_shape_by_property_label` | دالة |
| `فسدكس_باجيس_باج_جد_شاب_حسب_بروبيرتي_لابيل_قيمة` | `vsdx.pages.Page.find_shape_by_property_label_value` | دالة |
| `فسدكس_باجيس_باج_جد_شاب_حسب_نص` | `vsdx.pages.Page.find_shape_by_text` | دالة |
| `فسدكس_باجيس_باج_جد_شاب_حسب_يد` | `vsdx.pages.Page.find_shape_by_id` | دالة |
| `فسدكس_باجيس_باج_جد_شابيس_حسب_بروبيرتي_لابيل` | `vsdx.pages.Page.find_shapes_by_property_label` | دالة |
| `فسدكس_باجيس_باج_جد_شابيس_حسب_بروبيرتي_لابيل_قيمة` | `vsdx.pages.Page.find_shapes_by_property_label_value` | دالة |
| `فسدكس_باجيس_باج_جد_شابيس_حسب_ريجيكس` | `vsdx.pages.Page.find_shapes_by_regex` | دالة |
| `فسدكس_باجيس_باج_جد_شابيس_حسب_نص` | `vsdx.pages.Page.find_shapes_by_text` | دالة |
| `فسدكس_باجيس_باج_جد_شابيس_ويث_سام_ماستير` | `vsdx.pages.Page.find_shapes_with_same_master` | دالة |
| `فسدكس_باجيس_باج_جلب_كونيكتس` | `vsdx.pages.Page.get_connects` | دالة |
| `فسدكس_باجيس_باج_جلب_كونيكتورس_بيتوين` | `vsdx.pages.Page.get_connectors_between` | دالة |
| `فسدكس_باجيس_باج_سوب_شابيس` | `vsdx.pages.Page.sub_shapes` | دالة |
| `فسدكس_باجيس_باج_ضبط_أقصى_يدس` | `vsdx.pages.Page.set_max_ids` | دالة |
| `فسدكس_باجيس_باج_ضبط_اسم` | `vsdx.pages.Page.set_name` | دالة |
| `فسدكس_بريتي_برينت_يليمينت` | `vsdx.pretty_print_element` | دالة |
| `فسدكس_جيوميتري_جيوميتري` | `vsdx.geometry.Geometry` | دالة |
| `فسدكس_جيوميتري_جيوميتري_بدء_بوس` | `vsdx.geometry.Geometry.start_pos` | دالة |
| `فسدكس_جيوميتري_جيوميتري_رو` | `vsdx.geometry.GeometryRow` | دالة |
| `فسدكس_جيوميتري_جيوميتري_رو_إنشاء_رو_كسمل` | `vsdx.geometry.GeometryRow.create_row_xml` | دالة |
| `فسدكس_جيوميتري_جيوميتري_سيل` | `vsdx.geometry.GeometryCell` | دالة |
| `فسدكس_جيوميتري_جيوميتري_سيل_إنشاء_سيل_كسمل` | `vsdx.geometry.GeometryCell.create_cell_xml` | دالة |
| `فسدكس_جيوميتري_جيوميتري_ضبط_سطر_إلى` | `vsdx.geometry.Geometry.set_line_to` | دالة |
| `فسدكس_جيوميتري_جيوميتري_ضبط_موف_إلى` | `vsdx.geometry.Geometry.set_move_to` | دالة |
| `فسدكس_جيوميتري_جيوميتري_موف` | `vsdx.geometry.Geometry.move` | دالة |
| `فسدكس_شابيس_إلى_عشري` | `vsdx.shapes.to_float` | دالة |
| `فسدكس_شابيس_بيانات_بروبيرتي` | `vsdx.shapes.DataProperty` | دالة |
| `فسدكس_شابيس_بيانات_بروبيرتي_احذف_اتريبوت` | `vsdx.shapes.DataProperty.remove_attribute` | دالة |
| `فسدكس_شابيس_بيانات_بروبيرتي_جلب_اتريبوت` | `vsdx.shapes.DataProperty.get_attribute` | دالة |
| `فسدكس_شابيس_بيانات_بروبيرتي_ضبط_اتريبوت` | `vsdx.shapes.DataProperty.set_attribute` | دالة |
| `فسدكس_شابيس_سيل` | `vsdx.shapes.Cell` | دالة |
| `فسدكس_شابيس_شاب` | `vsdx.shapes.Shape` | دالة |
| `فسدكس_شابيس_شاب_ألحق_شاب` | `vsdx.shapes.Shape.append_shape` | دالة |
| `فسدكس_شابيس_شاب_ابلي_نص_صفّي` | `vsdx.shapes.Shape.apply_text_filter` | دالة |
| `فسدكس_شابيس_شاب_احذف` | `vsdx.shapes.Shape.remove` | دالة |
| `فسدكس_شابيس_شاب_امسح_كل_نص_فروم_كسمل` | `vsdx.shapes.Shape.clear_all_text_from_xml` | دالة |
| `فسدكس_شابيس_شاب_انسخ` | `vsdx.shapes.Shape.copy` | دالة |
| `فسدكس_شابيس_شاب_جد_ريبلاك` | `vsdx.shapes.Shape.find_replace` | دالة |
| `فسدكس_شابيس_شاب_جد_شاب_حسب_اتر` | `vsdx.shapes.Shape.find_shape_by_attr` | دالة |
| `فسدكس_شابيس_شاب_جد_شاب_حسب_بروبيرتي_لابيل` | `vsdx.shapes.Shape.find_shape_by_property_label` | دالة |
| `فسدكس_شابيس_شاب_جد_شاب_حسب_بروبيرتي_لابيل_قيمة` | `vsdx.shapes.Shape.find_shape_by_property_label_value` | دالة |
| `فسدكس_شابيس_شاب_جد_شاب_حسب_نص` | `vsdx.shapes.Shape.find_shape_by_text` | دالة |
| `فسدكس_شابيس_شاب_جد_شاب_حسب_يد` | `vsdx.shapes.Shape.find_shape_by_id` | دالة |
| `فسدكس_شابيس_شاب_جد_شابيس_حسب_بروبيرتي_لابيل` | `vsdx.shapes.Shape.find_shapes_by_property_label` | دالة |
| `فسدكس_شابيس_شاب_جد_شابيس_حسب_بروبيرتي_لابيل_قيمة` | `vsdx.shapes.Shape.find_shapes_by_property_label_value` | دالة |
| `فسدكس_شابيس_شاب_جد_شابيس_حسب_ريجيكس` | `vsdx.shapes.Shape.find_shapes_by_regex` | دالة |
| `فسدكس_شابيس_شاب_جد_شابيس_حسب_ماستير` | `vsdx.shapes.Shape.find_shapes_by_master` | دالة |
| `فسدكس_شابيس_شاب_جد_شابيس_حسب_نص` | `vsdx.shapes.Shape.find_shapes_by_text` | دالة |
| `فسدكس_شابيس_شاب_جد_شابيس_حسب_يد` | `vsdx.shapes.Shape.find_shapes_by_id` | دالة |
| `فسدكس_شابيس_شاب_جلب_أقصى_يد` | `vsdx.shapes.Shape.get_max_id` | دالة |
| `فسدكس_شابيس_شاب_سوب_شابيس` | `vsdx.shapes.Shape.sub_shapes` | دالة |
| `فسدكس_شابيس_شاب_سيل_فورمولا` | `vsdx.shapes.Shape.cell_formula` | دالة |
| `فسدكس_شابيس_شاب_سيل_قيمة` | `vsdx.shapes.Shape.cell_value` | دالة |
| `فسدكس_شابيس_شاب_شاب_قيمة` | `vsdx.shapes.Shape.shape_value` | دالة |
| `فسدكس_شابيس_شاب_ضبط_بدء_اند_فينيش` | `vsdx.shapes.Shape.set_start_and_finish` | دالة |
| `فسدكس_شابيس_شاب_ضبط_سيل_فورمولا` | `vsdx.shapes.Shape.set_cell_formula` | دالة |
| `فسدكس_شابيس_شاب_ضبط_سيل_قيمة` | `vsdx.shapes.Shape.set_cell_value` | دالة |
| `فسدكس_شابيس_شاب_موف` | `vsdx.shapes.Shape.move` | دالة |
| `فسدكس_فسدكسديف_فيسيو_ملف_ديف` | `vsdx.vsdxdiff.VisioFileDiff` | دالة |
| `فسدكس_فسدكسديف_فيسيو_ملف_ديف_اديد_ميمبيرس` | `vsdx.vsdxdiff.VisioFileDiff.added_members` | دالة |
| `فسدكس_فسدكسديف_فيسيو_ملف_ديف_بريك_كسمل_ينتو_أسطر` | `vsdx.vsdxdiff.VisioFileDiff.break_xml_into_lines` | دالة |
| `فسدكس_فسدكسديف_فيسيو_ملف_ديف_بريك_كل_كسمل_ينتو_أسطر` | `vsdx.vsdxdiff.VisioFileDiff.break_all_xml_into_lines` | دالة |
| `فسدكس_فسدكسديف_فيسيو_ملف_ديف_جلب_ملف_ديفس` | `vsdx.vsdxdiff.VisioFileDiff.get_file_diffs` | دالة |
| `فسدكس_فسدكسديف_فيسيو_ملف_ديف_ريموفيد_ميمبيرس` | `vsdx.vsdxdiff.VisioFileDiff.removed_members` | دالة |
| `فسدكس_فسدكسديف_فيسيو_ملف_ديف_كومبار_ميمبيرس` | `vsdx.vsdxdiff.VisioFileDiff.compare_members` | دالة |
| `فسدكس_فسدكسديف_فيسيو_ملف_ديف_كومون_ميمبيرس` | `vsdx.vsdxdiff.VisioFileDiff.common_members` | دالة |
| `فسدكس_فسدكسديف_فيسيو_ملف_ديف_يكستراكت_ملف_بيانات` | `vsdx.vsdxdiff.VisioFileDiff.extract_file_data` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف` | `vsdx.vsdxfile.VisioFile` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_أدرج_شاب` | `vsdx.vsdxfile.VisioFile.insert_shape` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_أضف_باج` | `vsdx.vsdxfile.VisioFile.add_page` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_أضف_باج_عند` | `vsdx.vsdxfile.VisioFile.add_page_at` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_أغلق_فسدكس` | `vsdx.vsdxfile.VisioFile.close_vsdx` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_ابلي_نص_كونتيكست` | `vsdx.vsdxfile.VisioFile.apply_text_context` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_احذف_باج_حسب_اسم` | `vsdx.vsdxfile.VisioFile.remove_page_by_name` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_احذف_باج_حسب_فهرس` | `vsdx.vsdxfile.VisioFile.remove_page_by_index` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_افتح_فسدكس_ملف` | `vsdx.vsdxfile.VisioFile.open_vsdx_file` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_انسخ_باج` | `vsdx.vsdxfile.VisioFile.copy_page` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_انسخ_شاب` | `vsdx.vsdxfile.VisioFile.copy_shape` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_بريتي_برينت_يليمينت` | `vsdx.vsdxfile.VisioFile.pretty_print_element` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_جلب_باج` | `vsdx.vsdxfile.VisioFile.get_page` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_جلب_باج_حسب_اسم` | `vsdx.vsdxfile.VisioFile.get_page_by_name` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_جلب_باج_ناميس` | `vsdx.vsdxfile.VisioFile.get_page_names` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_جلب_سوب_شابيس` | `vsdx.vsdxfile.VisioFile.get_sub_shapes` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_جلب_شاب_لوكاتيون` | `vsdx.vsdxfile.VisioFile.get_shape_location` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_جلب_شاب_نص` | `vsdx.vsdxfile.VisioFile.get_shape_text` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_جلب_شاب_يد` | `vsdx.vsdxfile.VisioFile.get_shape_id` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_جلب_ماستير_باج_حسب_يد` | `vsdx.vsdxfile.VisioFile.get_master_page_by_id` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_جينجا_إنشاء_فور_لوب_يف` | `vsdx.vsdxfile.VisioFile.jinja_create_for_loop_if` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_جينجا_باج_شويف` | `vsdx.vsdxfile.VisioFile.jinja_page_showif` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_جينجا_ريندير_شاب` | `vsdx.vsdxfile.VisioFile.jinja_render_shape` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_جينجا_ريندير_فسدكس` | `vsdx.vsdxfile.VisioFile.jinja_render_vsdx` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_جينجا_ضبط_سيلفس` | `vsdx.vsdxfile.VisioFile.jinja_set_selfs` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_حدّث_يدس` | `vsdx.vsdxfile.VisioFile.update_ids` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_حمّل_باجيس` | `vsdx.vsdxfile.VisioFile.load_pages` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_حمّل_ماستير_باجيس` | `vsdx.vsdxfile.VisioFile.load_master_pages` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_دوكومينت_ريلس` | `vsdx.vsdxfile.VisioFile.document_rels` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_ساف_فسدكس` | `vsdx.vsdxfile.VisioFile.save_vsdx` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_ضبط_جديد_يد` | `vsdx.vsdxfile.VisioFile.set_new_id` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_ضبط_شاب_لوكاتيون` | `vsdx.vsdxfile.VisioFile.set_shape_location` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_ضبط_شاب_نص` | `vsdx.vsdxfile.VisioFile.set_shape_text` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_نوت_افتح` | `vsdx.vsdxfile.VisioFileNotOpen` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_ونيسكاب_جينجا_ستاتيمينتس` | `vsdx.vsdxfile.VisioFile.unescape_jinja_statements` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_ينكريمينت_سوب_شاب_يدس` | `vsdx.vsdxfile.VisioFile.increment_sub_shape_ids` | دالة |
| `فسدكس_فسدكسفيل_فيسيو_ملف_ينكريمينت_شاب_يدس` | `vsdx.vsdxfile.VisioFile.increment_shape_ids` | دالة |
| `فسدكس_فسدكسفيل_كسمل_إلى_ملف` | `vsdx.vsdxfile.xml_to_file` | دالة |
| `فسدكس_فسدكسفيل_ملف_إلى_كسمل` | `vsdx.vsdxfile.file_to_xml` | دالة |
| `فسدكس_فورمولاي_انجل` | `vsdx.formulae.angle` | دالة |
| `فسدكس_فورمولاي_دياج_ويدث` | `vsdx.formulae.diag_width` | دالة |
| `فسدكس_فورمولاي_سينتير_كس` | `vsdx.formulae.center_x` | دالة |
| `فسدكس_فورمولاي_سينتير_ي` | `vsdx.formulae.center_y` | دالة |
| `فسدكس_فورمولاي_كالك_قيمة` | `vsdx.formulae.calc_value` | دالة |
| `فسدكس_فورمولاي_ميدل_كس` | `vsdx.formulae.middle_x` | دالة |
| `فسدكس_فورمولاي_ميدل_ي` | `vsdx.formulae.middle_y` | دالة |
| `فسدكس_فورمولاي_هيغت` | `vsdx.formulae.height` | دالة |
| `فسدكس_فورمولاي_ويدث` | `vsdx.formulae.width` | دالة |
| `فسدكس_فورمولاي_ويدث_كس_0` | `vsdx.formulae.width_x_0` | دالة |
| `فسدكس_فورمولاي_ويدث_كس_1` | `vsdx.formulae.width_x_1` | دالة |
| `فسدكس_كونيكتورس_كونيكت` | `vsdx.connectors.Connect` | دالة |
| `فسدكس_كونيكتورس_كونيكت_إنشاء` | `vsdx.connectors.Connect.create` | دالة |
| `فسدكس_ميديا_ميديا` | `vsdx.media.Media` | دالة |
| `فسدكس_باجيس_TYPE_تشيكينج` | `vsdx.pages.TYPE_CHECKING` | ثابت |
| `فسدكس_باجيس_باج_بوسيتيون_AFTER` | `vsdx.pages.PagePosition.AFTER` | ثابت |
| `فسدكس_باجيس_باج_بوسيتيون_END` | `vsdx.pages.PagePosition.END` | ثابت |
| `فسدكس_باجيس_باج_بوسيتيون_FIRST` | `vsdx.pages.PagePosition.FIRST` | ثابت |
| `فسدكس_باجيس_باج_بوسيتيون_LAST` | `vsdx.pages.PagePosition.LAST` | ثابت |
| `فسدكس_باجيس_باج_بوسيتيون_قبل` | `vsdx.pages.PagePosition.BEFORE` | ثابت |
