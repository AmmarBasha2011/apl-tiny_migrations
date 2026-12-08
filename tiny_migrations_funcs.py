"""مولّد تلقائياً — مكتبة tiny_migrations لـ APL.

مكتبة tiny_migrations للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tiny_migrations، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TINY_MIGRATIONS_FUNCS = {
    "تيني_ميجراتيونس_تيني_ميجراتيونس_تيني_ميجراتيونس": "tiny_migrations.tiny_migrations.TinyMigrations",
    "تيني_ميجراتيونس_تيني_ميجراتيونس_تيني_ميجراتيونس_جلب_ابليد_ميجراتيونس": "tiny_migrations.tiny_migrations.TinyMigrations.get_applied_migrations",
    "تيني_ميجراتيونس_تيني_ميجراتيونس_تيني_ميجراتيونس_ستامب": "tiny_migrations.tiny_migrations.TinyMigrations.stamp",
    "تيني_ميجراتيونس_تيني_ميجراتيونس_تيني_ميجراتيونس_ميجرات": "tiny_migrations.tiny_migrations.TinyMigrations.migrate",
    "تيني_ميجراتيونس_ميجراتيون_أساس_ميجراتيون_أساس": "tiny_migrations.migration_base.MigrationBase",
    "تيني_ميجراتيونس_ميجراتيون_أساس_ميجراتيون_أساس_وب": "tiny_migrations.migration_base.MigrationBase.up",
    "تيني_ميجراتيونس_وتيلس_دو_سوميثينج_وسيفول": "tiny_migrations.utils.do_something_useful",
}

TINY_MIGRATIONS_CONSTS = {
}

IMPORT_MODULES = ['tiny_migrations', 'tiny_migrations.migration_base', 'tiny_migrations.tiny_migrations', 'tiny_migrations.utils']
IMPORT_CHECK = r"(?<![\w.])(?:tiny_migrations)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TINY_MIGRATIONS_HELP = [
    "# tiny_migrations - مكتبة tiny_migrations للغة APL",
]

_TINY_MIGRATIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tiny_migrations_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TINY_MIGRATIONS_CONSTS:
        return TINY_MIGRATIONS_CONSTS[word]
    if word in TINY_MIGRATIONS_FUNCS:
        return TINY_MIGRATIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TINY_MIGRATIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TINY_MIGRATIONS_TOKEN.sub(_tiny_migrations_replace, text)
