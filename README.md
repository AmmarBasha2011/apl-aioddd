Last updated: 2026-12-08

# مكتبة aioddd للغة APL

مكتبة aioddd للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aioddd`.

## التثبيت

```
عمار مكتبة تحميل aioddd
```

أو من داخل مشروعك:

```apl
استورد aioddd
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aioddd`، فلازم تكون متسطبة:

```
pip install aioddd
```

## الكلمات اللي بتضيفها

**96 عنصراً عربياً** (الدوال: 94، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يود_اجريجاتيس_اجريجات` | `aioddd.aggregates.Aggregate` | دالة |
| `يود_اجريجاتيس_اجريجات_روت` | `aioddd.aggregates.AggregateRoot` | دالة |
| `يود_اجريجاتيس_اجريجات_روت_بول_اجريجات_يفينتس` | `aioddd.aggregates.AggregateRoot.pull_aggregate_events` | دالة |
| `يود_اجريجاتيس_اجريجات_روت_ريكورد_اجريجات_يفينت` | `aioddd.aggregates.AggregateRoot.record_aggregate_event` | دالة |
| `يود_سوبروسيس_سوبروسيس_نتيجة` | `aioddd.subprocess.SubprocessResult` | دالة |
| `يود_سوبروسيس_شغّل_سوبروسيس` | `aioddd.subprocess.run_subprocess` | دالة |
| `يود_قيمة_وبجيكتس_تيميستامب` | `aioddd.value_objects.Timestamp` | دالة |
| `يود_قيمة_وبجيكتس_تيميستامب_ديف` | `aioddd.value_objects.Timestamp.diff` | دالة |
| `يود_قيمة_وبجيكتس_تيميستامب_قيمة` | `aioddd.value_objects.Timestamp.value` | دالة |
| `يود_قيمة_وبجيكتس_تيميستامب_نو` | `aioddd.value_objects.Timestamp.now` | دالة |
| `يود_قيمة_وبجيكتس_نص_تاريخ_وقت` | `aioddd.value_objects.StrDateTime` | دالة |
| `يود_قيمة_وبجيكتس_نص_تاريخ_وقت_فورمات` | `aioddd.value_objects.StrDateTime.format` | دالة |
| `يود_قيمة_وبجيكتس_نص_تاريخ_وقت_قيمة` | `aioddd.value_objects.StrDateTime.value` | دالة |
| `يود_قيمة_وبجيكتس_نص_تاريخ_وقت_نو` | `aioddd.value_objects.StrDateTime.now` | دالة |
| `يود_قيمة_وبجيكتس_يد` | `aioddd.value_objects.Id` | دالة |
| `يود_قيمة_وبجيكتس_يد_جينيرات` | `aioddd.value_objects.Id.generate` | دالة |
| `يود_قيمة_وبجيكتس_يد_فاليدات` | `aioddd.value_objects.Id.validate` | دالة |
| `يود_قيمة_وبجيكتس_يد_قيمة` | `aioddd.value_objects.Id.value` | دالة |
| `يود_كقرس_ريسبونس` | `aioddd.cqrs.Response` | دالة |
| `يود_كقرس_سيمبل_كوماند_بوس` | `aioddd.cqrs.SimpleCommandBus` | دالة |
| `يود_كقرس_سيمبل_كوماند_بوس_أضف_هاندلير` | `aioddd.cqrs.SimpleCommandBus.add_handler` | دالة |
| `يود_كقرس_سيمبل_كوماند_بوس_ديسباتش` | `aioddd.cqrs.SimpleCommandBus.dispatch` | دالة |
| `يود_كقرس_سيمبل_كويري_بوس` | `aioddd.cqrs.SimpleQueryBus` | دالة |
| `يود_كقرس_سيمبل_كويري_بوس_أضف_هاندلير` | `aioddd.cqrs.SimpleQueryBus.add_handler` | دالة |
| `يود_كقرس_سيمبل_كويري_بوس_اسك` | `aioddd.cqrs.SimpleQueryBus.ask` | دالة |
| `يود_كقرس_كوماند` | `aioddd.cqrs.Command` | دالة |
| `يود_كقرس_كوماند_بوس` | `aioddd.cqrs.CommandBus` | دالة |
| `يود_كقرس_كوماند_بوس_ديسباتش` | `aioddd.cqrs.CommandBus.dispatch` | دالة |
| `يود_كقرس_كوماند_هاندلير` | `aioddd.cqrs.CommandHandler` | دالة |
| `يود_كقرس_كوماند_هاندلير_سوبسكريبيد_إلى` | `aioddd.cqrs.CommandHandler.subscribed_to` | دالة |
| `يود_كقرس_كوماند_هاندلير_هاندل` | `aioddd.cqrs.CommandHandler.handle` | دالة |
| `يود_كقرس_كويري` | `aioddd.cqrs.Query` | دالة |
| `يود_كقرس_كويري_بوس` | `aioddd.cqrs.QueryBus` | دالة |
| `يود_كقرس_كويري_بوس_اسك` | `aioddd.cqrs.QueryBus.ask` | دالة |
| `يود_كقرس_كويري_هاندلير` | `aioddd.cqrs.QueryHandler` | دالة |
| `يود_كقرس_كويري_هاندلير_سوبسكريبيد_إلى` | `aioddd.cqrs.QueryHandler.subscribed_to` | دالة |
| `يود_كقرس_كويري_هاندلير_هاندل` | `aioddd.cqrs.QueryHandler.handle` | دالة |
| `يود_وتيلس_جلب_سيمبل_لوجير` | `aioddd.utils.get_simple_logger` | دالة |
| `يود_وتيلس_جلب_صحيح_ينف` | `aioddd.utils.get_int_env` | دالة |
| `يود_وتيلس_جلب_عشري_ينف` | `aioddd.utils.get_float_env` | دالة |
| `يود_وتيلس_جلب_قائمة_نص_ينف` | `aioddd.utils.get_list_str_env` | دالة |
| `يود_وتيلس_جلب_منطقي_ينف` | `aioddd.utils.get_bool_env` | دالة |
| `يود_وتيلس_جلب_نص_ينف` | `aioddd.utils.get_str_env` | دالة |
| `يود_وتيلس_جلب_ينف` | `aioddd.utils.get_env` | دالة |
| `يود_وتيلس_ينف` | `aioddd.utils.env` | دالة |
| `يود_يرورس_أساس_خطأ` | `aioddd.errors.BaseError` | دالة |
| `يود_يرورس_أساس_خطأ_إنشاء` | `aioddd.errors.BaseError.create` | دالة |
| `يود_يرورس_أساس_خطأ_تيتل` | `aioddd.errors.BaseError.title` | دالة |
| `يود_يرورس_أساس_خطأ_ديتيل` | `aioddd.errors.BaseError.detail` | دالة |
| `يود_يرورس_أساس_خطأ_كود` | `aioddd.errors.BaseError.code` | دالة |
| `يود_يرورس_أساس_خطأ_ميتا` | `aioddd.errors.BaseError.meta` | دالة |
| `يود_يرورس_أساس_خطأ_ويث_استثناء` | `aioddd.errors.BaseError.with_exception` | دالة |
| `يود_يرورس_أساس_خطأ_يد` | `aioddd.errors.BaseError.id` | دالة |
| `يود_يرورس_أساس_خطأ_ينسور_ثير_هل_نوت_ا_سيستيم_يكسيت` | `aioddd.errors.BaseError.ensure_there_is_not_a_system_exit` | دالة |
| `يود_يرورس_باد_ريكويست_خطأ` | `aioddd.errors.BadRequestError` | دالة |
| `يود_يرورس_تاريخ_وقت_ينفاليد_خطأ` | `aioddd.errors.DateTimeInvalidError` | دالة |
| `يود_يرورس_تيميستامب_ينفاليد_خطأ` | `aioddd.errors.TimestampInvalidError` | دالة |
| `يود_يرورس_ريس` | `aioddd.errors.raise_` | دالة |
| `يود_يرورس_فوربيدين_خطأ` | `aioddd.errors.ForbiddenError` | دالة |
| `يود_يرورس_كوماند_نوت_ريجيستيريد_خطأ` | `aioddd.errors.CommandNotRegisteredError` | دالة |
| `يود_يرورس_كونفليكت_خطأ` | `aioddd.errors.ConflictError` | دالة |
| `يود_يرورس_كويري_نوت_ريجيستيريد_خطأ` | `aioddd.errors.QueryNotRegisteredError` | دالة |
| `يود_يرورس_نوت_فاوند_خطأ` | `aioddd.errors.NotFoundError` | دالة |
| `يود_يرورس_وناوثوريزيد_خطأ` | `aioddd.errors.UnauthorizedError` | دالة |
| `يود_يرورس_ونكنون_خطأ` | `aioddd.errors.UnknownError` | دالة |
| `يود_يرورس_يد_ينفاليد_خطأ` | `aioddd.errors.IdInvalidError` | دالة |
| `يود_يرورس_يفينت_مابير_نوت_فاوند_خطأ` | `aioddd.errors.EventMapperNotFoundError` | دالة |
| `يود_يرورس_يفينت_نوت_بوبليشيد_خطأ` | `aioddd.errors.EventNotPublishedError` | دالة |
| `يود_يفينتس_إعداد_يفينت_مابيرس` | `aioddd.events.ConfigEventMappers` | دالة |
| `يود_يفينتس_إعداد_يفينت_مابيرس_أضف` | `aioddd.events.ConfigEventMappers.add` | دالة |
| `يود_يفينتس_إعداد_يفينت_مابيرس_كل` | `aioddd.events.ConfigEventMappers.all` | دالة |
| `يود_يفينتس_جد_يفينت_مابير_حسب_اسم` | `aioddd.events.find_event_mapper_by_name` | دالة |
| `يود_يفينتس_جد_يفينت_مابير_حسب_نوع` | `aioddd.events.find_event_mapper_by_type` | دالة |
| `يود_يفينتس_سيمبل_يفينت_بوس` | `aioddd.events.SimpleEventBus` | دالة |
| `يود_يفينتس_سيمبل_يفينت_بوس_أضف_هاندلير` | `aioddd.events.SimpleEventBus.add_handler` | دالة |
| `يود_يفينتس_سيمبل_يفينت_بوس_نوتيفي` | `aioddd.events.SimpleEventBus.notify` | دالة |
| `يود_يفينتس_يفينت` | `aioddd.events.Event` | دالة |
| `يود_يفينتس_يفينت_بوبليشير` | `aioddd.events.EventPublisher` | دالة |
| `يود_يفينتس_يفينت_بوبليشير_بوبليش` | `aioddd.events.EventPublisher.publish` | دالة |
| `يود_يفينتس_يفينت_بوبليشيرس` | `aioddd.events.EventPublishers` | دالة |
| `يود_يفينتس_يفينت_بوبليشيرس_أضف` | `aioddd.events.EventPublishers.add` | دالة |
| `يود_يفينتس_يفينت_بوبليشيرس_بوبليش` | `aioddd.events.EventPublishers.publish` | دالة |
| `يود_يفينتس_يفينت_بوس` | `aioddd.events.EventBus` | دالة |
| `يود_يفينتس_يفينت_بوس_نوتيفي` | `aioddd.events.EventBus.notify` | دالة |
| `يود_يفينتس_يفينت_مابير` | `aioddd.events.EventMapper` | دالة |
| `يود_يفينتس_يفينت_مابير_بيلونجس_إلى` | `aioddd.events.EventMapper.belongs_to` | دالة |
| `يود_يفينتس_يفينت_مابير_ديكود` | `aioddd.events.EventMapper.decode` | دالة |
| `يود_يفينتس_يفينت_مابير_طبّق_اتريبوتيس` | `aioddd.events.EventMapper.map_attributes` | دالة |
| `يود_يفينتس_يفينت_مابير_ينكود` | `aioddd.events.EventMapper.encode` | دالة |
| `يود_يفينتس_يفينت_هاندلير` | `aioddd.events.EventHandler` | دالة |
| `يود_يفينتس_يفينت_هاندلير_سوبسكريبيد_إلى` | `aioddd.events.EventHandler.subscribed_to` | دالة |
| `يود_يفينتس_يفينت_هاندلير_هاندل` | `aioddd.events.EventHandler.handle` | دالة |
| `يود_يفينتس_ينتيرنال_يفينت_بوبليشير` | `aioddd.events.InternalEventPublisher` | دالة |
| `يود_يفينتس_ينتيرنال_يفينت_بوبليشير_بوبليش` | `aioddd.events.InternalEventPublisher.publish` | دالة |
| `يود_سوبروسيس_افتراضي_WAIT_FLAG_SLEEP` | `aioddd.subprocess.DEFAULT_WAIT_FLAG_SLEEP` | ثابت |
| `يود_وتيلس_نوتسيت` | `aioddd.utils.NOTSET` | ثابت |
