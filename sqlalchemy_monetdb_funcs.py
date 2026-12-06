"""مولّد تلقائياً — مكتبة sqlalchemy_monetdb لـ APL.

مكتبة sqlalchemy_monetdb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqlalchemy_monetdb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLALCHEMY_MONETDB_FUNCS = {
    "سقلالتشيمي_مونيتدب_أساس_مونيت_يدينتيفير_بريبارير": "sqlalchemy_monetdb.base.MonetIdentifierPreparer",
    "سقلالتشيمي_مونيتدب_أساس_مونيت_يكسيكوتيون_كونتيكست": "sqlalchemy_monetdb.base.MonetExecutionContext",
    "سقلالتشيمي_مونيتدب_أساس_مونيت_يكسيكوتيون_كونتيكست_جلب_كولومن_افتراضي": "sqlalchemy_monetdb.base.MonetExecutionContext.get_column_default",
    "سقلالتشيمي_مونيتدب_أساس_مونيت_يكسيكوتيون_كونتيكست_فير_تسلسل": "sqlalchemy_monetdb.base.MonetExecutionContext.fire_sequence",
    "سقلالتشيمي_مونيتدب_دياليكت_كوت": "sqlalchemy_monetdb.dialect.quote",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت": "sqlalchemy_monetdb.dialect.MonetDialect",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_إنشاء_كونيكت_ارجس": "sqlalchemy_monetdb.dialect.MonetDialect.create_connect_args",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_إنشاء_يكسيكوتيون_كونتيكست": "sqlalchemy_monetdb.dialect.MonetDialect.create_execution_context",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_جلب_بك_كونسترينت": "sqlalchemy_monetdb.dialect.MonetDialect.get_pk_constraint",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_جلب_تابل_ناميس": "sqlalchemy_monetdb.dialect.MonetDialect.get_table_names",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_جلب_تسلسل_ناميس": "sqlalchemy_monetdb.dialect.MonetDialect.get_sequence_names",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_جلب_تشيك_كونسترينتس": "sqlalchemy_monetdb.dialect.MonetDialect.get_check_constraints",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_جلب_تيمب_تابل_ناميس": "sqlalchemy_monetdb.dialect.MonetDialect.get_temp_table_names",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_جلب_ستشيما_ناميس": "sqlalchemy_monetdb.dialect.MonetDialect.get_schema_names",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_جلب_عرض_ديفينيتيون": "sqlalchemy_monetdb.dialect.MonetDialect.get_view_definition",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_جلب_عرض_ناميس": "sqlalchemy_monetdb.dialect.MonetDialect.get_view_names",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_جلب_فريد_كونسترينتس": "sqlalchemy_monetdb.dialect.MonetDialect.get_unique_constraints",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_جلب_فوريجن_مفاتيح": "sqlalchemy_monetdb.dialect.MonetDialect.get_foreign_keys",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_جلب_كولومنس": "sqlalchemy_monetdb.dialect.MonetDialect.get_columns",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_جلب_مولتي_فوريجن_مفاتيح": "sqlalchemy_monetdb.dialect.MonetDialect.get_multi_foreign_keys",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_جلب_مولتي_كولومنس": "sqlalchemy_monetdb.dialect.MonetDialect.get_multi_columns",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_جلب_مولتي_ينديكسيس": "sqlalchemy_monetdb.dialect.MonetDialect.get_multi_indexes",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_جلب_يسولاتيون_ليفيل": "sqlalchemy_monetdb.dialect.MonetDialect.get_isolation_level",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_جلب_يسولاتيون_ليفيل_قيم": "sqlalchemy_monetdb.dialect.MonetDialect.get_isolation_level_values",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_جلب_ينديكسيس": "sqlalchemy_monetdb.dialect.MonetDialect.get_indexes",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_دبابي": "sqlalchemy_monetdb.dialect.MonetDialect.dbapi",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_دو_رولباك": "sqlalchemy_monetdb.dialect.MonetDialect.do_rollback",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_دو_كوميت": "sqlalchemy_monetdb.dialect.MonetDialect.do_commit",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_ضبط_يسولاتيون_ليفيل": "sqlalchemy_monetdb.dialect.MonetDialect.set_isolation_level",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_يمبورت_دبابي": "sqlalchemy_monetdb.dialect.MonetDialect.import_dbapi",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_يملك_تابل": "sqlalchemy_monetdb.dialect.MonetDialect.has_table",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_يملك_تسلسل": "sqlalchemy_monetdb.dialect.MonetDialect.has_sequence",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_دياليكت_يملك_فهرس": "sqlalchemy_monetdb.dialect.MonetDialect.has_index",
    "سقلالتشيمي_مونيتدب_دياليكت_مونيت_يمبل": "sqlalchemy_monetdb.dialect.MonetImpl",
    "سقلالتشيمي_مونيتدب_ريكويريمينتس_ريكويريمينتس": "sqlalchemy_monetdb.requirements.Requirements",
    "سقلالتشيمي_مونيتدب_ريكويريمينتس_ريكويريمينتس_جلب_وردير_حسب_كولاتيون": "sqlalchemy_monetdb.requirements.Requirements.get_order_by_collation",
    "سقلالتشيمي_مونيتدب_ريكويريمينتس_ريكويريمينتس_جلب_يسولاتيون_ليفيلس": "sqlalchemy_monetdb.requirements.Requirements.get_isolation_levels",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_DDL_كومبيلير": "sqlalchemy_monetdb.compiler.MonetDDLCompiler",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_DDL_كومبيلير_جلب_كولومن_سبيسيفيكاتيون": "sqlalchemy_monetdb.compiler.MonetDDLCompiler.get_column_specification",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_DDL_كومبيلير_ديفين_كونسترينت_كاسكاديس": "sqlalchemy_monetdb.compiler.MonetDDLCompiler.define_constraint_cascades",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_DDL_كومبيلير_فيسيت_أسقط_تسلسل": "sqlalchemy_monetdb.compiler.MonetDDLCompiler.visit_drop_sequence",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_DDL_كومبيلير_فيسيت_إنشاء_تسلسل": "sqlalchemy_monetdb.compiler.MonetDDLCompiler.visit_create_sequence",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_DDL_كومبيلير_فيسيت_إنشاء_فهرس": "sqlalchemy_monetdb.compiler.MonetDDLCompiler.visit_create_index",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_DDL_كومبيلير_فيسيت_يدينتيتي_كولومن": "sqlalchemy_monetdb.compiler.MonetDDLCompiler.visit_identity_column",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_كومبيلير": "sqlalchemy_monetdb.compiler.MonetCompiler",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_كومبيلير_بيندبارام_نص": "sqlalchemy_monetdb.compiler.MonetCompiler.bindparam_string",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_كومبيلير_حد_كلاوس": "sqlalchemy_monetdb.compiler.MonetCompiler.limit_clause",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_كومبيلير_حدّث_فروم_كلاوس": "sqlalchemy_monetdb.compiler.MonetCompiler.update_from_clause",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_كومبيلير_ريندير_ليتيرال_قيمة": "sqlalchemy_monetdb.compiler.MonetCompiler.render_literal_value",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_كومبيلير_فيسيت_تسلسل": "sqlalchemy_monetdb.compiler.MonetCompiler.visit_sequence",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_كومبيلير_فيسيت_جسون_جيتيتيم_وب_بيناري": "sqlalchemy_monetdb.compiler.MonetCompiler.visit_json_getitem_op_binary",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_كومبيلير_فيسيت_جسون_مسار_جيتيتيم_وب_بيناري": "sqlalchemy_monetdb.compiler.MonetCompiler.visit_json_path_getitem_op_binary",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_كومبيلير_فيسيت_ريجيكسب_ريبلاك_وب_بيناري": "sqlalchemy_monetdb.compiler.MonetCompiler.visit_regexp_replace_op_binary",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_كومبيلير_فيسيت_ريجيكسب_طابق_وب_بيناري": "sqlalchemy_monetdb.compiler.MonetCompiler.visit_regexp_match_op_binary",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_كومبيلير_فيسيت_ليك_وب_بيناري": "sqlalchemy_monetdb.compiler.MonetCompiler.visit_like_op_binary",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_كومبيلير_فيسيت_مود": "sqlalchemy_monetdb.compiler.MonetCompiler.visit_mod",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_كومبيلير_فيسيت_نوت_ريجيكسب_طابق_وب_بيناري": "sqlalchemy_monetdb.compiler.MonetCompiler.visit_not_regexp_match_op_binary",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_كومبيلير_فيسيت_ني": "sqlalchemy_monetdb.compiler.MonetCompiler.visit_ne",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_كومبيلير_فيسيت_يكستينديد_اربط": "sqlalchemy_monetdb.compiler.MonetCompiler.visit_extended_join",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_كومبيلير_فيسيت_يمبتي_ضبط_وب_يكسبر": "sqlalchemy_monetdb.compiler.MonetCompiler.visit_empty_set_op_expr",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_كومبيلير_فيسيت_يمبتي_ضبط_يكسبر": "sqlalchemy_monetdb.compiler.MonetCompiler.visit_empty_set_expr",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_نوع_كومبيلير": "sqlalchemy_monetdb.compiler.MonetTypeCompiler",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_نوع_كومبيلير_فيسيت_INET": "sqlalchemy_monetdb.compiler.MonetTypeCompiler.visit_INET",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_نوع_كومبيلير_فيسيت_JSON": "sqlalchemy_monetdb.compiler.MonetTypeCompiler.visit_JSON",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_نوع_كومبيلير_فيسيت_JSON_مسار": "sqlalchemy_monetdb.compiler.MonetTypeCompiler.visit_JSONPath",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_نوع_كومبيلير_فيسيت_TIME": "sqlalchemy_monetdb.compiler.MonetTypeCompiler.visit_TIME",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_نوع_كومبيلير_فيسيت_URL": "sqlalchemy_monetdb.compiler.MonetTypeCompiler.visit_URL",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_نوع_كومبيلير_فيسيت_UUID": "sqlalchemy_monetdb.compiler.MonetTypeCompiler.visit_UUID",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_نوع_كومبيلير_فيسيت_WRD": "sqlalchemy_monetdb.compiler.MonetTypeCompiler.visit_WRD",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_نوع_كومبيلير_فيسيت_تاريخ_ووقت": "sqlalchemy_monetdb.compiler.MonetTypeCompiler.visit_datetime",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_نوع_كومبيلير_فيسيت_تيميستامب": "sqlalchemy_monetdb.compiler.MonetTypeCompiler.visit_TIMESTAMP",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_نوع_كومبيلير_فيسيت_تينينت": "sqlalchemy_monetdb.compiler.MonetTypeCompiler.visit_TINYINT",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_نوع_كومبيلير_فيسيت_داوبل_بريسيسيون": "sqlalchemy_monetdb.compiler.MonetTypeCompiler.visit_DOUBLE_PRECISION",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_نوع_كومبيلير_فيسيت_فارتشار": "sqlalchemy_monetdb.compiler.MonetTypeCompiler.visit_VARCHAR",
    "سقلالتشيمي_مونيتدب_كومبيلير_مونيت_نوع_كومبيلير_فيسيت_ويد": "sqlalchemy_monetdb.compiler.MonetTypeCompiler.visit_uuid",
    "سقلالتشيمي_مونيتدب_مونيتدب_أنواع_DATE": "sqlalchemy_monetdb.monetdb_types.DATE",
    "سقلالتشيمي_مونيتدب_مونيتدب_أنواع_DATE_ليتيرال_بروسيسور": "sqlalchemy_monetdb.monetdb_types.DATE.literal_processor",
    "سقلالتشيمي_مونيتدب_مونيتدب_أنواع_INET": "sqlalchemy_monetdb.monetdb_types.INET",
    "سقلالتشيمي_مونيتدب_مونيتدب_أنواع_JSON_مسار_نوع": "sqlalchemy_monetdb.monetdb_types.JSONPathType",
    "سقلالتشيمي_مونيتدب_مونيتدب_أنواع_JSON_مسار_نوع_بيند_بروسيسور": "sqlalchemy_monetdb.monetdb_types.JSONPathType.bind_processor",
    "سقلالتشيمي_مونيتدب_مونيتدب_أنواع_JSON_مسار_نوع_ليتيرال_بروسيسور": "sqlalchemy_monetdb.monetdb_types.JSONPathType.literal_processor",
    "سقلالتشيمي_مونيتدب_مونيتدب_أنواع_MDB_JSON": "sqlalchemy_monetdb.monetdb_types.MDB_JSON",
    "سقلالتشيمي_مونيتدب_مونيتدب_أنواع_MDB_UUID": "sqlalchemy_monetdb.monetdb_types.MDB_UUID",
    "سقلالتشيمي_مونيتدب_مونيتدب_أنواع_TIME": "sqlalchemy_monetdb.monetdb_types.TIME",
    "سقلالتشيمي_مونيتدب_مونيتدب_أنواع_TIME_ليتيرال_بروسيسور": "sqlalchemy_monetdb.monetdb_types.TIME.literal_processor",
    "سقلالتشيمي_مونيتدب_مونيتدب_أنواع_URL": "sqlalchemy_monetdb.monetdb_types.URL",
    "سقلالتشيمي_مونيتدب_مونيتدب_أنواع_WRD": "sqlalchemy_monetdb.monetdb_types.WRD",
    "سقلالتشيمي_مونيتدب_مونيتدب_أنواع_تاريخ_ووقت": "sqlalchemy_monetdb.monetdb_types.DATETIME",
    "سقلالتشيمي_مونيتدب_مونيتدب_أنواع_تاريخ_ووقت_ليتيرال_بروسيسور": "sqlalchemy_monetdb.monetdb_types.DATETIME.literal_processor",
    "سقلالتشيمي_مونيتدب_مونيتدب_أنواع_تينينت": "sqlalchemy_monetdb.monetdb_types.TINYINT",
    "سقلالتشيمي_مونيتدب_مونيتدب_أنواع_جسونباث": "sqlalchemy_monetdb.monetdb_types.JSONPATH",
    "سقلالتشيمي_مونيتدب_مونيتدب_أنواع_داوبل_بريسيسيون": "sqlalchemy_monetdb.monetdb_types.DOUBLE_PRECISION",
}

SQLALCHEMY_MONETDB_CONSTS = {
    "سقلالتشيمي_مونيتدب_مونيتدب_أنواع_TYPE_تشيكينج": "sqlalchemy_monetdb.monetdb_types.TYPE_CHECKING",
}

IMPORT_MODULES = ['sqlalchemy_monetdb', 'sqlalchemy_monetdb.base', 'sqlalchemy_monetdb.compiler', 'sqlalchemy_monetdb.dialect', 'sqlalchemy_monetdb.monetdb_types', 'sqlalchemy_monetdb.requirements']
IMPORT_CHECK = r"(?<![\w.])(?:sqlalchemy_monetdb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLALCHEMY_MONETDB_HELP = [
    "# sqlalchemy_monetdb - مكتبة sqlalchemy_monetdb للغة APL",
]

_SQLALCHEMY_MONETDB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlalchemy_monetdb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLALCHEMY_MONETDB_CONSTS:
        return SQLALCHEMY_MONETDB_CONSTS[word]
    if word in SQLALCHEMY_MONETDB_FUNCS:
        return SQLALCHEMY_MONETDB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLALCHEMY_MONETDB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLALCHEMY_MONETDB_TOKEN.sub(_sqlalchemy_monetdb_replace, text)
