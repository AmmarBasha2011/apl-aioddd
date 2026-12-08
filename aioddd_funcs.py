"""مولّد تلقائياً — مكتبة aioddd لـ APL.

مكتبة aioddd للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aioddd، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIODDD_FUNCS = {
    "يود_اجريجاتيس_اجريجات": "aioddd.aggregates.Aggregate",
    "يود_اجريجاتيس_اجريجات_روت": "aioddd.aggregates.AggregateRoot",
    "يود_اجريجاتيس_اجريجات_روت_بول_اجريجات_يفينتس": "aioddd.aggregates.AggregateRoot.pull_aggregate_events",
    "يود_اجريجاتيس_اجريجات_روت_ريكورد_اجريجات_يفينت": "aioddd.aggregates.AggregateRoot.record_aggregate_event",
    "يود_سوبروسيس_سوبروسيس_نتيجة": "aioddd.subprocess.SubprocessResult",
    "يود_سوبروسيس_شغّل_سوبروسيس": "aioddd.subprocess.run_subprocess",
    "يود_قيمة_وبجيكتس_تيميستامب": "aioddd.value_objects.Timestamp",
    "يود_قيمة_وبجيكتس_تيميستامب_ديف": "aioddd.value_objects.Timestamp.diff",
    "يود_قيمة_وبجيكتس_تيميستامب_قيمة": "aioddd.value_objects.Timestamp.value",
    "يود_قيمة_وبجيكتس_تيميستامب_نو": "aioddd.value_objects.Timestamp.now",
    "يود_قيمة_وبجيكتس_نص_تاريخ_وقت": "aioddd.value_objects.StrDateTime",
    "يود_قيمة_وبجيكتس_نص_تاريخ_وقت_فورمات": "aioddd.value_objects.StrDateTime.format",
    "يود_قيمة_وبجيكتس_نص_تاريخ_وقت_قيمة": "aioddd.value_objects.StrDateTime.value",
    "يود_قيمة_وبجيكتس_نص_تاريخ_وقت_نو": "aioddd.value_objects.StrDateTime.now",
    "يود_قيمة_وبجيكتس_يد": "aioddd.value_objects.Id",
    "يود_قيمة_وبجيكتس_يد_جينيرات": "aioddd.value_objects.Id.generate",
    "يود_قيمة_وبجيكتس_يد_فاليدات": "aioddd.value_objects.Id.validate",
    "يود_قيمة_وبجيكتس_يد_قيمة": "aioddd.value_objects.Id.value",
    "يود_كقرس_ريسبونس": "aioddd.cqrs.Response",
    "يود_كقرس_سيمبل_كوماند_بوس": "aioddd.cqrs.SimpleCommandBus",
    "يود_كقرس_سيمبل_كوماند_بوس_أضف_هاندلير": "aioddd.cqrs.SimpleCommandBus.add_handler",
    "يود_كقرس_سيمبل_كوماند_بوس_ديسباتش": "aioddd.cqrs.SimpleCommandBus.dispatch",
    "يود_كقرس_سيمبل_كويري_بوس": "aioddd.cqrs.SimpleQueryBus",
    "يود_كقرس_سيمبل_كويري_بوس_أضف_هاندلير": "aioddd.cqrs.SimpleQueryBus.add_handler",
    "يود_كقرس_سيمبل_كويري_بوس_اسك": "aioddd.cqrs.SimpleQueryBus.ask",
    "يود_كقرس_كوماند": "aioddd.cqrs.Command",
    "يود_كقرس_كوماند_بوس": "aioddd.cqrs.CommandBus",
    "يود_كقرس_كوماند_بوس_ديسباتش": "aioddd.cqrs.CommandBus.dispatch",
    "يود_كقرس_كوماند_هاندلير": "aioddd.cqrs.CommandHandler",
    "يود_كقرس_كوماند_هاندلير_سوبسكريبيد_إلى": "aioddd.cqrs.CommandHandler.subscribed_to",
    "يود_كقرس_كوماند_هاندلير_هاندل": "aioddd.cqrs.CommandHandler.handle",
    "يود_كقرس_كويري": "aioddd.cqrs.Query",
    "يود_كقرس_كويري_بوس": "aioddd.cqrs.QueryBus",
    "يود_كقرس_كويري_بوس_اسك": "aioddd.cqrs.QueryBus.ask",
    "يود_كقرس_كويري_هاندلير": "aioddd.cqrs.QueryHandler",
    "يود_كقرس_كويري_هاندلير_سوبسكريبيد_إلى": "aioddd.cqrs.QueryHandler.subscribed_to",
    "يود_كقرس_كويري_هاندلير_هاندل": "aioddd.cqrs.QueryHandler.handle",
    "يود_وتيلس_جلب_سيمبل_لوجير": "aioddd.utils.get_simple_logger",
    "يود_وتيلس_جلب_صحيح_ينف": "aioddd.utils.get_int_env",
    "يود_وتيلس_جلب_عشري_ينف": "aioddd.utils.get_float_env",
    "يود_وتيلس_جلب_قائمة_نص_ينف": "aioddd.utils.get_list_str_env",
    "يود_وتيلس_جلب_منطقي_ينف": "aioddd.utils.get_bool_env",
    "يود_وتيلس_جلب_نص_ينف": "aioddd.utils.get_str_env",
    "يود_وتيلس_جلب_ينف": "aioddd.utils.get_env",
    "يود_وتيلس_ينف": "aioddd.utils.env",
    "يود_يرورس_أساس_خطأ": "aioddd.errors.BaseError",
    "يود_يرورس_أساس_خطأ_إنشاء": "aioddd.errors.BaseError.create",
    "يود_يرورس_أساس_خطأ_تيتل": "aioddd.errors.BaseError.title",
    "يود_يرورس_أساس_خطأ_ديتيل": "aioddd.errors.BaseError.detail",
    "يود_يرورس_أساس_خطأ_كود": "aioddd.errors.BaseError.code",
    "يود_يرورس_أساس_خطأ_ميتا": "aioddd.errors.BaseError.meta",
    "يود_يرورس_أساس_خطأ_ويث_استثناء": "aioddd.errors.BaseError.with_exception",
    "يود_يرورس_أساس_خطأ_يد": "aioddd.errors.BaseError.id",
    "يود_يرورس_أساس_خطأ_ينسور_ثير_هل_نوت_ا_سيستيم_يكسيت": "aioddd.errors.BaseError.ensure_there_is_not_a_system_exit",
    "يود_يرورس_باد_ريكويست_خطأ": "aioddd.errors.BadRequestError",
    "يود_يرورس_تاريخ_وقت_ينفاليد_خطأ": "aioddd.errors.DateTimeInvalidError",
    "يود_يرورس_تيميستامب_ينفاليد_خطأ": "aioddd.errors.TimestampInvalidError",
    "يود_يرورس_ريس": "aioddd.errors.raise_",
    "يود_يرورس_فوربيدين_خطأ": "aioddd.errors.ForbiddenError",
    "يود_يرورس_كوماند_نوت_ريجيستيريد_خطأ": "aioddd.errors.CommandNotRegisteredError",
    "يود_يرورس_كونفليكت_خطأ": "aioddd.errors.ConflictError",
    "يود_يرورس_كويري_نوت_ريجيستيريد_خطأ": "aioddd.errors.QueryNotRegisteredError",
    "يود_يرورس_نوت_فاوند_خطأ": "aioddd.errors.NotFoundError",
    "يود_يرورس_وناوثوريزيد_خطأ": "aioddd.errors.UnauthorizedError",
    "يود_يرورس_ونكنون_خطأ": "aioddd.errors.UnknownError",
    "يود_يرورس_يد_ينفاليد_خطأ": "aioddd.errors.IdInvalidError",
    "يود_يرورس_يفينت_مابير_نوت_فاوند_خطأ": "aioddd.errors.EventMapperNotFoundError",
    "يود_يرورس_يفينت_نوت_بوبليشيد_خطأ": "aioddd.errors.EventNotPublishedError",
    "يود_يفينتس_إعداد_يفينت_مابيرس": "aioddd.events.ConfigEventMappers",
    "يود_يفينتس_إعداد_يفينت_مابيرس_أضف": "aioddd.events.ConfigEventMappers.add",
    "يود_يفينتس_إعداد_يفينت_مابيرس_كل": "aioddd.events.ConfigEventMappers.all",
    "يود_يفينتس_جد_يفينت_مابير_حسب_اسم": "aioddd.events.find_event_mapper_by_name",
    "يود_يفينتس_جد_يفينت_مابير_حسب_نوع": "aioddd.events.find_event_mapper_by_type",
    "يود_يفينتس_سيمبل_يفينت_بوس": "aioddd.events.SimpleEventBus",
    "يود_يفينتس_سيمبل_يفينت_بوس_أضف_هاندلير": "aioddd.events.SimpleEventBus.add_handler",
    "يود_يفينتس_سيمبل_يفينت_بوس_نوتيفي": "aioddd.events.SimpleEventBus.notify",
    "يود_يفينتس_يفينت": "aioddd.events.Event",
    "يود_يفينتس_يفينت_بوبليشير": "aioddd.events.EventPublisher",
    "يود_يفينتس_يفينت_بوبليشير_بوبليش": "aioddd.events.EventPublisher.publish",
    "يود_يفينتس_يفينت_بوبليشيرس": "aioddd.events.EventPublishers",
    "يود_يفينتس_يفينت_بوبليشيرس_أضف": "aioddd.events.EventPublishers.add",
    "يود_يفينتس_يفينت_بوبليشيرس_بوبليش": "aioddd.events.EventPublishers.publish",
    "يود_يفينتس_يفينت_بوس": "aioddd.events.EventBus",
    "يود_يفينتس_يفينت_بوس_نوتيفي": "aioddd.events.EventBus.notify",
    "يود_يفينتس_يفينت_مابير": "aioddd.events.EventMapper",
    "يود_يفينتس_يفينت_مابير_بيلونجس_إلى": "aioddd.events.EventMapper.belongs_to",
    "يود_يفينتس_يفينت_مابير_ديكود": "aioddd.events.EventMapper.decode",
    "يود_يفينتس_يفينت_مابير_طبّق_اتريبوتيس": "aioddd.events.EventMapper.map_attributes",
    "يود_يفينتس_يفينت_مابير_ينكود": "aioddd.events.EventMapper.encode",
    "يود_يفينتس_يفينت_هاندلير": "aioddd.events.EventHandler",
    "يود_يفينتس_يفينت_هاندلير_سوبسكريبيد_إلى": "aioddd.events.EventHandler.subscribed_to",
    "يود_يفينتس_يفينت_هاندلير_هاندل": "aioddd.events.EventHandler.handle",
    "يود_يفينتس_ينتيرنال_يفينت_بوبليشير": "aioddd.events.InternalEventPublisher",
    "يود_يفينتس_ينتيرنال_يفينت_بوبليشير_بوبليش": "aioddd.events.InternalEventPublisher.publish",
}

AIODDD_CONSTS = {
    "يود_سوبروسيس_افتراضي_WAIT_FLAG_SLEEP": "aioddd.subprocess.DEFAULT_WAIT_FLAG_SLEEP",
    "يود_وتيلس_نوتسيت": "aioddd.utils.NOTSET",
}

IMPORT_MODULES = ['aioddd', 'aioddd.aggregates', 'aioddd.cqrs', 'aioddd.errors', 'aioddd.events', 'aioddd.subprocess', 'aioddd.utils', 'aioddd.value_objects']
IMPORT_CHECK = r"(?<![\w.])(?:aioddd)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIODDD_HELP = [
    "# aioddd - مكتبة aioddd للغة APL",
]

_AIODDD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aioddd_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIODDD_CONSTS:
        return AIODDD_CONSTS[word]
    if word in AIODDD_FUNCS:
        return AIODDD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIODDD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIODDD_TOKEN.sub(_aioddd_replace, text)
