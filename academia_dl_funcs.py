"""مولّد تلقائياً — مكتبة academia_dl لـ APL.

مكتبة academia_dl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية academia_dl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ACADEMIA_DL_FUNCS = {
    "اكاديميا_دل_إنشاء_سيسيون": "academia_dl.create_session",
    "اكاديميا_دل_باتش": "academia_dl.batch",
    "اكاديميا_دل_بارس_اكاديميك_كويري": "academia_dl.parse_academic_query",
    "اكاديميا_دل_تدفق_دونلود": "academia_dl.stream_download",
    "اكاديميا_دل_جلب_اوثور": "academia_dl.get_author",
    "اكاديميا_دل_جلب_توبيك": "academia_dl.get_topic",
    "اكاديميا_دل_جلب_ريلاتيد": "academia_dl.get_related",
    "اكاديميا_دل_جلب_كلي_سبيك": "academia_dl.get_cli_spec",
    "اكاديميا_دل_دونلود": "academia_dl.download",
    "اكاديميا_دل_ديدوبليكات_بابيرس": "academia_dl.deduplicate_papers",
    "اكاديميا_دل_ريسولف_بابير": "academia_dl.resolve_paper",
    "اكاديميا_دل_ريندير_بابير_كارد": "academia_dl.render_paper_card",
    "اكاديميا_دل_ريندير_بروجريس_بار": "academia_dl.render_progress_bar",
    "اكاديميا_دل_ساف_جلب": "academia_dl.safe_get",
    "اكاديميا_دل_سكور_اند_رانك_بابيرس": "academia_dl.score_and_rank_papers",
    "اكاديميا_دل_سلوجيفي_سيتاتيون_توكين": "academia_dl.slugify_citation_token",
    "اكاديميا_دل_سيت": "academia_dl.cite",
    "اكاديميا_دل_سيرتش": "academia_dl.search",
    "اكاديميا_دل_شو_هيلب": "academia_dl.show_help",
    "اكاديميا_دل_فورمات_بايتات": "academia_dl.format_bytes",
    "اكاديميا_دل_كلين_سلوج": "academia_dl.clean_slug",
    "اكاديميا_دل_كولورس": "academia_dl.Colors",
    "اكاديميا_دل_مين": "academia_dl.main",
    "اكاديميا_دل_نورماليز_اكاديميك_كويري_نص": "academia_dl.normalize_academic_query_text",
    "اكاديميا_دل_نورماليز_تارجيت": "academia_dl.normalize_target",
    "اكاديميا_دل_يكستراكت_ثيماتيك_كلوستيرس": "academia_dl.extract_thematic_clusters",
    "اكاديميا_دل_ينريتش_ويث_كروسريف": "academia_dl.enrich_with_crossref",
}

ACADEMIA_DL_CONSTS = {
}

IMPORT_MODULES = ['academia_dl']
IMPORT_CHECK = r"(?<![\w.])(?:academia_dl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ACADEMIA_DL_HELP = [
    "# academia_dl - مكتبة academia_dl للغة APL",
]

_ACADEMIA_DL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _academia_dl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ACADEMIA_DL_CONSTS:
        return ACADEMIA_DL_CONSTS[word]
    if word in ACADEMIA_DL_FUNCS:
        return ACADEMIA_DL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ACADEMIA_DL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ACADEMIA_DL_TOKEN.sub(_academia_dl_replace, text)
