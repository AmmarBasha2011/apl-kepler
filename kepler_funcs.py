"""مولّد تلقائياً — مكتبة kepler لـ APL.

مكتبة kepler للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kepler، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KEPLER_FUNCS = {
    "كيبلير_تيمير_ب": "kepler.timer.p",
    "كيبلير_تيمير_تيمينج_يفينت": "kepler.timer.TimingEvent",
    "كيبلير_تيمير_تيمينج_يفينت_جسون": "kepler.timer.TimingEvent.json",
    "كيبلير_تيمير_دوراتيون": "kepler.timer.duration",
    "كيبلير_تيمير_فرق_زمني_فورماتير": "kepler.timer.TimedeltaFormatter",
    "كيبلير_تيمير_فرق_زمني_فورماتير_فورمات": "kepler.timer.TimedeltaFormatter.format",
    "كيبلير_تيمير_كورينت_وقت": "kepler.timer.current_time",
    "كيبلير_تيمير_وقت": "kepler.timer.time",
    "كيبلير_ريبورتينج_بريل_بريل_بار_تشر": "kepler.reporting.brail.brail_bar_chr",
    "كيبلير_ريبورتينج_بريل_بريل_بارس": "kepler.reporting.brail.brail_bars",
    "كيبلير_ريبورتينج_ريبورتير_ريتش_ريبورتير": "kepler.reporting.reporter.RichReporter",
    "كيبلير_ريبورتينج_ريبورتير_ريتش_ريبورتير_ريبورت": "kepler.reporting.reporter.RichReporter.report",
    "كيبلير_ريبورتينج_ستاتيستيك_ستاتيستيك": "kepler.reporting.statistic.Statistic",
    "كيبلير_ريبورتينج_ستاتيستيك_ستاتيستيك_فورمات": "kepler.reporting.statistic.Statistic.format",
    "كيبلير_ريبورتينج_ستاتيستيك_ستاتيستيك_ميتاداتا": "kepler.reporting.statistic.Statistic.metadata",
    "كيبلير_ريبورتينج_ستاتيستيك_ستاتيستيك_ميسور": "kepler.reporting.statistic.Statistic.measure",
    "كيبلير_ريبورتينج_فورمات_بايتات_فورماتير": "kepler.reporting.format.BytesFormatter",
    "كيبلير_ريبورتينج_فورمات_بايتات_فورماتير_فورمات": "kepler.reporting.format.BytesFormatter.format",
    "كيبلير_ريبورتينج_فورمات_بريتي": "kepler.reporting.format.Pretty",
    "كيبلير_ريبورتينج_فورمات_بريتي_فورمات": "kepler.reporting.format.Pretty.format",
    "كيبلير_ريبورتينج_فورمات_سباركلين": "kepler.reporting.format.Sparkline",
    "كيبلير_ريبورتينج_فورمات_سباركلين_بريل_سباركلين": "kepler.reporting.format.Sparkline.brail_sparkline",
    "كيبلير_ريبورتينج_فورمات_سباركلين_فورمات": "kepler.reporting.format.Sparkline.format",
    "كيبلير_ريبورتينج_فورمات_فورماتير": "kepler.reporting.format.Formatter",
    "كيبلير_ريبورتينج_فورمات_فورماتير_فورمات": "kepler.reporting.format.Formatter.format",
    "كيبلير_ريبورتينج_فورمات_ميتاداتا": "kepler.reporting.format.Metadata",
    "كيبلير_ريبورتينج_فورمات_ميتاداتا_بيانات_مدى": "kepler.reporting.format.Metadata.data_range",
    "كيبلير_ريبورتينج_فورمات_ميتاداتا_هيست_بيانات_مدى": "kepler.reporting.format.Metadata.hist_data_range",
    "كيبلير_ريبورتينج_كولور_HLS_كولور_جرادينت": "kepler.reporting.color.HLSColorGradient",
    "كيبلير_ريبورتينج_كولور_HLS_كولور_جرادينت_ريتش_كولور": "kepler.reporting.color.HLSColorGradient.rich_color",
    "كيبلير_ريبورتينج_كولور_HLS_كولور_جرادينت_سجل_فيتور_نورم": "kepler.reporting.color.HLSColorGradient.log_feature_norm",
    "كيبلير_ريبورتينج_كولور_HLS_كولور_جرادينت_فيتور_نورم": "kepler.reporting.color.HLSColorGradient.feature_norm",
    "كيبلير_ريبورتينج_كولور_HLS_كولور_جرادينت_كولور": "kepler.reporting.color.HLSColorGradient.color",
    "كيبلير_ريبورتينج_كولور_HLS_كولور_جرادينت_هلس": "kepler.reporting.color.HLSColorGradient.hls",
    "كيبلير_ريبورتينج_ونيتس_بايتات": "kepler.reporting.units.Bytes",
    "كيبلير_ريبورتينج_ونيتس_بايتات_بيست_ونيت": "kepler.reporting.units.Bytes.best_unit",
    "كيبلير_ريبورتينج_ونيتس_متري_بريفيكس": "kepler.reporting.units.MetricPrefix",
    "كيبلير_ريبورتينج_ونيتس_متري_بريفيكس_افتراضي": "kepler.reporting.units.MetricPrefix.default",
    "كيبلير_ريبورتينج_ونيتس_متري_بريفيكس_فورمات_ونيت": "kepler.reporting.units.MetricPrefix.format_unit",
    "كيبلير_ريبورتينج_ونيتس_وقت": "kepler.reporting.units.Time",
    "كيبلير_ريبورتينج_ونيتس_وقت_فورمات": "kepler.reporting.units.Time.format",
    "كيبلير_ريبورتينج_ونيتس_وقت_فورمات_نانوس": "kepler.reporting.units.Time.format_nanos",
    "كيبلير_ريبورتينج_ونيتس_ونيت": "kepler.reporting.units.Unit",
    "كيبلير_ريبورتينج_ونيتس_ونيت_افتراضي": "kepler.reporting.units.Unit.default",
    "كيبلير_ريبورتينج_ونيتس_ونيت_بيست_ونيت": "kepler.reporting.units.Unit.best_unit",
    "كيبلير_ريبورتينج_ونيتس_ونيت_فورمات": "kepler.reporting.units.Unit.format",
    "كيبلير_سكوب_سجل": "kepler.scope.log",
    "كيبلير_سكوب_سكوب": "kepler.scope.Scope",
    "كيبلير_سكوب_سكوب_2": "kepler.scope.scope",
    "كيبلير_سكوب_سكوب_جسون": "kepler.scope.Scope.json",
    "كيبلير_سكوب_سكوب_سجل": "kepler.scope.Scope.log",
    "كيبلير_سكوب_سكوب_فروم_جسون": "kepler.scope.Scope.from_json",
    "كيبلير_سكوب_سكوب_كورينت": "kepler.scope.Scope.current",
    "كيبلير_سكوب_سكوب_يكسبورت": "kepler.scope.Scope.export",
    "كيبلير_سكوب_يمبورت_يفينتس": "kepler.scope.import_events",
    "كيبلير_ميموري_GC_فرق_يفينت": "kepler.memory.GCDeltaEvent",
    "كيبلير_ميموري_RSS_ميموري_يفينت": "kepler.memory.RSSMemoryEvent",
    "كيبلير_ميموري_رس": "kepler.memory.rss",
    "كيبلير_ميموري_وبجيكتس": "kepler.memory.objects",
    "كيبلير_وقت_اند_ريبورت": "kepler.time_and_report",
    "كيبلير_يفينت_كالير_ID": "kepler.event.CallerID",
    "كيبلير_يفينت_كالير_ID_جسون": "kepler.event.CallerID.json",
    "كيبلير_يفينت_كالير_ID_فروم_فرام": "kepler.event.CallerID.from_frame",
    "كيبلير_يفينت_كالير_ID_فروم_فن": "kepler.event.CallerID.from_fn",
    "كيبلير_يفينت_كالير_ID_فروم_كالير": "kepler.event.CallerID.from_caller",
    "كيبلير_يفينت_يفينت": "kepler.event.Event",
    "كيبلير_يفينت_يفينت_جسون": "kepler.event.Event.json",
}

KEPLER_CONSTS = {
    "كيبلير_تيمير_وفسيت": "kepler.timer.OFFSET",
}

IMPORT_MODULES = ['kepler', 'kepler.event', 'kepler.measurement', 'kepler.memory', 'kepler.report', 'kepler.reporting.brail', 'kepler.reporting.color', 'kepler.reporting.format', 'kepler.reporting.reporter', 'kepler.reporting.statistic', 'kepler.reporting.units', 'kepler.scope', 'kepler.timer']
IMPORT_CHECK = r"(?<![\w.])(?:kepler)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KEPLER_HELP = [
    "# kepler - مكتبة kepler للغة APL",
]

_KEPLER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kepler_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KEPLER_CONSTS:
        return KEPLER_CONSTS[word]
    if word in KEPLER_FUNCS:
        return KEPLER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KEPLER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KEPLER_TOKEN.sub(_kepler_replace, text)
