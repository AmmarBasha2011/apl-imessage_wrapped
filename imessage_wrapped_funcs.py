"""مولّد تلقائياً — مكتبة imessage_wrapped لـ APL.

مكتبة imessage_wrapped للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية imessage_wrapped، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IMESSAGE_WRAPPED_FUNCS = {
    "يميساج_ورابيد_اناليزير_NLP_إحصاءات_اناليزير": "imessage_wrapped.analyzer.NLPStatisticsAnalyzer",
    "يميساج_ورابيد_اناليزير_NLP_إحصاءات_اناليزير_اناليز": "imessage_wrapped.analyzer.NLPStatisticsAnalyzer.analyze",
    "يميساج_ورابيد_اناليزير_إحصاءات_اناليزير": "imessage_wrapped.analyzer.StatisticsAnalyzer",
    "يميساج_ورابيد_اناليزير_إحصاءات_اناليزير_اناليز": "imessage_wrapped.analyzer.StatisticsAnalyzer.analyze",
    "يميساج_ورابيد_اناليزير_راو_إحصاءات_اناليزير": "imessage_wrapped.analyzer.RawStatisticsAnalyzer",
    "يميساج_ورابيد_اناليزير_راو_إحصاءات_اناليزير_اناليز": "imessage_wrapped.analyzer.RawStatisticsAnalyzer.analyze",
    "يميساج_ورابيد_بيرميسيونس_بيرميسيون_خطأ": "imessage_wrapped.permissions.PermissionError",
    "يميساج_ورابيد_بيرميسيونس_تشيك_داتاباس_اكسيس": "imessage_wrapped.permissions.check_database_access",
    "يميساج_ورابيد_بيرميسيونس_ديسبلي_بيرميسيون_خطأ": "imessage_wrapped.permissions.display_permission_error",
    "يميساج_ورابيد_بيرميسيونس_ريكوير_داتاباس_اكسيس": "imessage_wrapped.permissions.require_database_access",
    "يميساج_ورابيد_دب_ريدير_داتاباس_ريدير": "imessage_wrapped.db_reader.DatabaseReader",
    "يميساج_ورابيد_دب_ريدير_داتاباس_ريدير_أغلق": "imessage_wrapped.db_reader.DatabaseReader.close",
    "يميساج_ورابيد_دب_ريدير_داتاباس_ريدير_جلب_تابل_كولومنس": "imessage_wrapped.db_reader.DatabaseReader.get_table_columns",
    "يميساج_ورابيد_دب_ريدير_داتاباس_ريدير_فيتش_تشات_بارتيسيبانتس": "imessage_wrapped.db_reader.DatabaseReader.fetch_chat_participants",
    "يميساج_ورابيد_دب_ريدير_داتاباس_ريدير_فيتش_ميساجيس": "imessage_wrapped.db_reader.DatabaseReader.fetch_messages",
    "يميساج_ورابيد_دب_ريدير_داتاباس_ريدير_فيتش_ميساجيس_حسب_جويدس": "imessage_wrapped.db_reader.DatabaseReader.fetch_messages_by_guids",
    "يميساج_ورابيد_دب_ريدير_داتاباس_ريدير_كونيكت": "imessage_wrapped.db_reader.DatabaseReader.connect",
    "يميساج_ورابيد_ديسبليس_أساس_ديسبلي": "imessage_wrapped.displays.base.Display",
    "يميساج_ورابيد_ديسبليس_أساس_ديسبلي_ريندير": "imessage_wrapped.displays.base.Display.render",
    "يميساج_ورابيد_ديسبليس_تيرمينال_تيرمينال_ديسبلي": "imessage_wrapped.displays.terminal.TerminalDisplay",
    "يميساج_ورابيد_ديسبليس_تيرمينال_تيرمينال_ديسبلي_ريندير": "imessage_wrapped.displays.terminal.TerminalDisplay.render",
    "يميساج_ورابيد_ديسبليس_تيرمينال_تيرمينال_ديسبلي_ريندير_بريف": "imessage_wrapped.displays.terminal.TerminalDisplay.render_brief",
    "يميساج_ورابيد_سيرفيك_ميساج_بروسيسور": "imessage_wrapped.service.MessageProcessor",
    "يميساج_ورابيد_سيرفيك_ميساج_بروسيسور_بروسيس_سنة": "imessage_wrapped.service.MessageProcessor.process_year",
    "يميساج_ورابيد_سيرفيك_ميساج_سيرفيك": "imessage_wrapped.service.MessageService",
    "يميساج_ورابيد_سيرفيك_ميساج_سيرفيك_يكسبورت_سنة": "imessage_wrapped.service.MessageService.export_year",
    "يميساج_ورابيد_سينتيمينت_ليكسيكا_سينتيمينت_نتيجة": "imessage_wrapped.sentiment.lexica.SentimentResult",
    "يميساج_ورابيد_سينتيمينت_ليكسيكا_ليكسيكال_سينتيمينت_اناليزير": "imessage_wrapped.sentiment.lexica.LexicalSentimentAnalyzer",
    "يميساج_ورابيد_سينتيمينت_ليكسيكا_ليكسيكال_سينتيمينت_اناليزير_اناليز": "imessage_wrapped.sentiment.lexica.LexicalSentimentAnalyzer.analyze",
    "يميساج_ورابيد_سينتيمينت_وتيلس_كومبوت_سينتيمينت_فور_يكسبورت": "imessage_wrapped.sentiment_utils.compute_sentiment_for_export",
    "يميساج_ورابيد_غوست_فيلتيرس_ابلي_كونفيرساتيون_فيلتيرس": "imessage_wrapped.ghost.filters.apply_conversation_filters",
    "يميساج_ورابيد_غوست_فيلتيرس_ريسيفيد_إلى_سينت_راتيو_صفّي": "imessage_wrapped.ghost.filters.received_to_sent_ratio_filter",
    "يميساج_ورابيد_غوست_فيلتيرس_كونفيرساتيون_صفّي": "imessage_wrapped.ghost.filters.ConversationFilter",
    "يميساج_ورابيد_غوست_فيلتيرس_مينيموم_إجمالي_ميساجيس_صفّي": "imessage_wrapped.ghost.filters.minimum_total_messages_filter",
    "يميساج_ورابيد_غوست_فيلتيرس_مينيموم_ريسبونسيس_صفّي": "imessage_wrapped.ghost.filters.minimum_responses_filter",
    "يميساج_ورابيد_غوست_ميتريكس_غوست_إحصاءات": "imessage_wrapped.ghost.metrics.GhostStats",
    "يميساج_ورابيد_غوست_ميتريكس_كومبوت_غوست_إحصاءات": "imessage_wrapped.ghost.metrics.compute_ghost_stats",
    "يميساج_ورابيد_فراس_وتيلس_كومبوت_فراسيس_فور_يكسبورت": "imessage_wrapped.phrase_utils.compute_phrases_for_export",
    "يميساج_ورابيد_فراسيس_توكينيزير_توكينيزيد_ميساج": "imessage_wrapped.phrases.tokenizer.TokenizedMessage",
    "يميساج_ورابيد_فراسيس_توكينيزير_سيمبل_توكينيزير": "imessage_wrapped.phrases.tokenizer.SimpleTokenizer",
    "يميساج_ورابيد_فراسيس_توكينيزير_سيمبل_توكينيزير_توكينيز": "imessage_wrapped.phrases.tokenizer.SimpleTokenizer.tokenize",
    "يميساج_ورابيد_فراسيس_توكينيزير_سيمبل_توكينيزير_توكينيز_ميساجيس": "imessage_wrapped.phrases.tokenizer.SimpleTokenizer.tokenize_messages",
    "يميساج_ورابيد_فراسيس_توكينيزير_سيمبل_توكينيزير_سينتينسيس": "imessage_wrapped.phrases.tokenizer.SimpleTokenizer.sentences",
    "يميساج_ورابيد_فراسيس_سكورينج_تف_يدف_سكورير": "imessage_wrapped.phrases.scoring.TfIdfScorer",
    "يميساج_ورابيد_فراسيس_سكورينج_تف_يدف_سكورير_سكور": "imessage_wrapped.phrases.scoring.TfIdfScorer.score",
    "يميساج_ورابيد_فراسيس_سكورينج_سكوريد_فراس": "imessage_wrapped.phrases.scoring.ScoredPhrase",
    "يميساج_ورابيد_فراسيس_سكورينج_فريكوينسي_سكورير": "imessage_wrapped.phrases.scoring.FrequencyScorer",
    "يميساج_ورابيد_فراسيس_سكورينج_فريكوينسي_سكورير_سكور": "imessage_wrapped.phrases.scoring.FrequencyScorer.score",
    "يميساج_ورابيد_فراسيس_يكستراكتور_فراس_بوكيت": "imessage_wrapped.phrases.extractor.PhraseBucket",
    "يميساج_ورابيد_فراسيس_يكستراكتور_فراس_حالة": "imessage_wrapped.phrases.extractor.PhraseStat",
    "يميساج_ورابيد_فراسيس_يكستراكتور_فراس_يكستراكتور": "imessage_wrapped.phrases.extractor.PhraseExtractor",
    "يميساج_ورابيد_فراسيس_يكستراكتور_فراس_يكستراكتور_يكستراكت": "imessage_wrapped.phrases.extractor.PhraseExtractor.extract",
    "يميساج_ورابيد_فراسيس_يكستراكتور_فراس_يكستراكتيون_إعداد": "imessage_wrapped.phrases.extractor.PhraseExtractionConfig",
    "يميساج_ورابيد_فراسيس_يكستراكتور_فراس_يكستراكتيون_نتيجة": "imessage_wrapped.phrases.extractor.PhraseExtractionResult",
    "يميساج_ورابيد_فراسيس_يكستراكتور_كونتاكت_فراس_إحصاءات": "imessage_wrapped.phrases.extractor.ContactPhraseStats",
    "يميساج_ورابيد_فراسيس_يكستراكتور_يمبروفيد_ديدوب_وفيرلابس_خيار_1_سمارت_سوبسيت": "imessage_wrapped.phrases.extractor_improved.dedupe_overlaps_option1_smart_subset",
    "يميساج_ورابيد_فراسيس_يكستراكتور_يمبروفيد_ديدوب_وفيرلابس_خيار_2_نو_سوبسيت_ريموفال": "imessage_wrapped.phrases.extractor_improved.dedupe_overlaps_option2_no_subset_removal",
    "يميساج_ورابيد_فراسيس_يكستراكتور_يمبروفيد_ديدوب_وفيرلابس_خيار_3_كونتيكستوال": "imessage_wrapped.phrases.extractor_improved.dedupe_overlaps_option3_contextual",
    "يميساج_ورابيد_فراسيس_يكستراكتور_يمبروفيد_ديدوب_وفيرلابس_خيار_4_بيديريكتيونال": "imessage_wrapped.phrases.extractor_improved.dedupe_overlaps_option4_bidirectional",
    "يميساج_ورابيد_كلي_اناليز_كوماند": "imessage_wrapped.cli.analyze_command",
    "يميساج_ورابيد_كلي_بارس_ارجس": "imessage_wrapped.cli.parse_args",
    "يميساج_ورابيد_كلي_كومبار_كوماند": "imessage_wrapped.cli.compare_command",
    "يميساج_ورابيد_كلي_مين": "imessage_wrapped.cli.main",
    "يميساج_ورابيد_كلي_يكسبورت_كوماند": "imessage_wrapped.cli.export_command",
    "يميساج_ورابيد_كونتاكتس_تشيك_كونتاكتس_اكسيس": "imessage_wrapped.contacts.check_contacts_access",
    "يميساج_ورابيد_كونتاكتس_كونتاكتس_ريدير": "imessage_wrapped.contacts.ContactsReader",
    "يميساج_ورابيد_كونتاكتس_كونتاكتس_ريدير_أغلق": "imessage_wrapped.contacts.ContactsReader.close",
    "يميساج_ورابيد_كونتاكتس_كونتاكتس_ريدير_بويلد_كونتاكت_طبّق": "imessage_wrapped.contacts.ContactsReader.build_contact_map",
    "يميساج_ورابيد_كونتاكتس_كونتاكتس_ريدير_كونيكت": "imessage_wrapped.contacts.ContactsReader.connect",
    "يميساج_ورابيد_كونتاكتس_كونتاكتس_ريدير_لوكوب_كونتاكت": "imessage_wrapped.contacts.ContactsReader.lookup_contact",
    "يميساج_ورابيد_كونتاكتس_ينريتش_كونفيرساتيونس_ويث_كونتاكتس": "imessage_wrapped.contacts.enrich_conversations_with_contacts",
    "يميساج_ورابيد_لودير_يكسبورت_لودير": "imessage_wrapped.loader.ExportLoader",
    "يميساج_ورابيد_لودير_يكسبورت_لودير_حمّل": "imessage_wrapped.loader.ExportLoader.load",
    "يميساج_ورابيد_لودير_يكسبورت_لودير_حمّل_فروم_جسون": "imessage_wrapped.loader.ExportLoader.load_from_json",
    "يميساج_ورابيد_لودير_يكسبورت_لودير_حمّل_فروم_جسونل": "imessage_wrapped.loader.ExportLoader.load_from_jsonl",
    "يميساج_ورابيد_موديلس_تاباك": "imessage_wrapped.models.Tapback",
    "يميساج_ورابيد_موديلس_كونفيرساتيون": "imessage_wrapped.models.Conversation",
    "يميساج_ورابيد_موديلس_ميساج": "imessage_wrapped.models.Message",
    "يميساج_ورابيد_موديلس_يكسبورت_بيانات": "imessage_wrapped.models.ExportData",
    "يميساج_ورابيد_ميتاداتا_جلب_دمج_فيرسيون": "imessage_wrapped.metadata.get_dmg_version",
    "يميساج_ورابيد_ميتاداتا_جلب_سدك_فيرسيون": "imessage_wrapped.metadata.get_sdk_version",
    "يميساج_ورابيد_ميتاداتا_جينيرات_وسير_فينجيربرينت": "imessage_wrapped.metadata.generate_user_fingerprint",
    "يميساج_ورابيد_ميتاداتا_جينيرات_ونلوك_كود": "imessage_wrapped.metadata.generate_unlock_code",
    "يميساج_ورابيد_ميتاداتا_كوليكت_ميتاداتا": "imessage_wrapped.metadata.collect_metadata",
    "يميساج_ورابيد_وبلودير_إحصاءات_وبلودير": "imessage_wrapped.uploader.StatsUploader",
    "يميساج_ورابيد_وبلودير_إحصاءات_وبلودير_وبلود": "imessage_wrapped.uploader.StatsUploader.upload",
    "يميساج_ورابيد_وبلودير_كومباريسون_وبلودير": "imessage_wrapped.uploader.ComparisonUploader",
    "يميساج_ورابيد_وبلودير_كومباريسون_وبلودير_وبلود_كومباريسون": "imessage_wrapped.uploader.ComparisonUploader.upload_comparison",
    "يميساج_ورابيد_وتيلس_ابل_تيميستامب_إلى_تاريخ_ووقت": "imessage_wrapped.utils.apple_timestamp_to_datetime",
    "يميساج_ورابيد_وتيلس_تاريخ_ووقت_إلى_ابل_تيميستامب": "imessage_wrapped.utils.datetime_to_apple_timestamp",
    "يميساج_ورابيد_وتيلس_جلب_تاباك_نوع": "imessage_wrapped.utils.get_tapback_type",
    "يميساج_ورابيد_وتيلس_جلب_وسير_فول_اسم": "imessage_wrapped.utils.get_user_full_name",
    "يميساج_ورابيد_وتيلس_ريدابل_دوراتيون": "imessage_wrapped.utils.readable_duration",
    "يميساج_ورابيد_وتيلس_سانيتيز_إحصاءات_فور_يكسبورت": "imessage_wrapped.utils.sanitize_statistics_for_export",
    "يميساج_ورابيد_وتيلس_ستريب_جويد_بريفيكس": "imessage_wrapped.utils.strip_guid_prefix",
    "يميساج_ورابيد_وتيلس_عدد_يموجيس": "imessage_wrapped.utils.count_emojis",
    "يميساج_ورابيد_وتيلس_كالكولات_اقرأ_دوراتيون": "imessage_wrapped.utils.calculate_read_duration",
    "يميساج_ورابيد_وتيلس_هل_تاباك": "imessage_wrapped.utils.is_tapback",
    "يميساج_ورابيد_وتيلس_يكستراكت_نص_فروم_اتريبوتيد_بودي": "imessage_wrapped.utils.extract_text_from_attributed_body",
    "يميساج_ورابيد_وتيلس_يكستراكت_هيدراتيد_كونتاكت_بيانات": "imessage_wrapped.utils.extract_hydrated_contact_data",
    "يميساج_ورابيد_يكسبورتير_JSONL_سيرياليزير": "imessage_wrapped.exporter.JSONLSerializer",
    "يميساج_ورابيد_يكسبورتير_JSONL_سيرياليزير_سيرياليز": "imessage_wrapped.exporter.JSONLSerializer.serialize",
    "يميساج_ورابيد_يكسبورتير_JSON_سيرياليزير": "imessage_wrapped.exporter.JSONSerializer",
    "يميساج_ورابيد_يكسبورتير_JSON_سيرياليزير_سيرياليز": "imessage_wrapped.exporter.JSONSerializer.serialize",
    "يميساج_ورابيد_يكسبورتير_سيرياليزير": "imessage_wrapped.exporter.Serializer",
    "يميساج_ورابيد_يكسبورتير_سيرياليزير_سيرياليز": "imessage_wrapped.exporter.Serializer.serialize",
    "يميساج_ورابيد_يكسبورتير_يكسبورتير": "imessage_wrapped.exporter.Exporter",
    "يميساج_ورابيد_يكسبورتير_يكسبورتير_يكسبورت_إلى_ملف": "imessage_wrapped.exporter.Exporter.export_to_file",
    "يميساج_ورابيد_يكسبورتير_يكسبورتير_يكسبورت_إلى_نص": "imessage_wrapped.exporter.Exporter.export_to_string",
}

IMESSAGE_WRAPPED_CONSTS = {
    "يميساج_ورابيد_اناليزير_MAX_ستارتير_يكسامبليس": "imessage_wrapped.analyzer.MAX_STARTER_EXAMPLES",
    "يميساج_ورابيد_اناليزير_TOP_كونفيرساتيون_MIN_TOKEN_طول": "imessage_wrapped.analyzer.TOP_CONVERSATION_MIN_TOKEN_LENGTH",
    "يميساج_ورابيد_اناليزير_TOP_كونفيرساتيون_WORD_LIMIT": "imessage_wrapped.analyzer.TOP_CONVERSATION_WORD_LIMIT",
    "يميساج_ورابيد_اناليزير_TOP_كونفيرساتيون_فراس_LIMIT": "imessage_wrapped.analyzer.TOP_CONVERSATION_PHRASE_LIMIT",
    "يميساج_ورابيد_اناليزير_TOP_كونفيرساتيون_فراس_MIN_تشاراكتيرس": "imessage_wrapped.analyzer.TOP_CONVERSATION_PHRASE_MIN_CHARACTERS",
    "يميساج_ورابيد_اناليزير_TOP_كونفيرساتيون_فراس_MIN_وكورينسيس": "imessage_wrapped.analyzer.TOP_CONVERSATION_PHRASE_MIN_OCCURRENCES",
    "يميساج_ورابيد_اناليزير_كراشاوت_MIN_ستريك": "imessage_wrapped.analyzer.CRASHOUT_MIN_STREAK",
    "يميساج_ورابيد_اناليزير_كراشاوت_SCORE_مولتيبلير": "imessage_wrapped.analyzer.CRASHOUT_SCORE_MULTIPLIER",
    "يميساج_ورابيد_اناليزير_كونفيرساتيون_سيسيون_GAP_HOURS": "imessage_wrapped.analyzer.CONVERSATION_SESSION_GAP_HOURS",
    "يميساج_ورابيد_بيرميسيونس_افتراضي_DB_PATH": "imessage_wrapped.permissions.DEFAULT_DB_PATH",
    "يميساج_ورابيد_سيرفيك_ME": "imessage_wrapped.service.ME",
    "يميساج_ورابيد_سينتيمينت_ليكسيكا_ليكسيكال_سينتيمينت_اناليزير_MAX_TOKEN_ريدوكتيون": "imessage_wrapped.sentiment.lexica.LexicalSentimentAnalyzer.MAX_TOKEN_REDUCTION",
    "يميساج_ورابيد_سينتيمينت_ليكسيكا_ليكسيكال_سينتيمينت_اناليزير_MAX_يكسكلاماتيون_يمفاسيس": "imessage_wrapped.sentiment.lexica.LexicalSentimentAnalyzer.MAX_EXCLAMATION_EMPHASIS",
    "يميساج_ورابيد_سينتيمينت_ليكسيكا_ليكسيكال_سينتيمينت_اناليزير_سينتيمينت_ثريشولد": "imessage_wrapped.sentiment.lexica.LexicalSentimentAnalyzer.SENTIMENT_THRESHOLD",
    "يميساج_ورابيد_سينتيمينت_ليكسيكا_ليكسيكال_سينتيمينت_اناليزير_فاريانك_باسيلين": "imessage_wrapped.sentiment.lexica.LexicalSentimentAnalyzer.VARIANCE_BASELINE",
    "يميساج_ورابيد_سينتيمينت_ليكسيكا_ليكسيكال_سينتيمينت_اناليزير_نورماليزير": "imessage_wrapped.sentiment.lexica.LexicalSentimentAnalyzer.NORMALIZER",
    "يميساج_ورابيد_سينتيمينت_ليكسيكا_ليكسيكال_سينتيمينت_اناليزير_نيجاتيون_نافذة": "imessage_wrapped.sentiment.lexica.LexicalSentimentAnalyzer.NEGATION_WINDOW",
    "يميساج_ورابيد_فراسيس_يكستراكتور_ستوبوردس_FILE": "imessage_wrapped.phrases.extractor.STOPWORDS_FILE",
    "يميساج_ورابيد_فراسيس_يكستراكتور_ستوبوردس_باكاج": "imessage_wrapped.phrases.extractor.STOPWORDS_PACKAGE",
    "يميساج_ورابيد_وبلودير_API_BASE_URL": "imessage_wrapped.uploader.API_BASE_URL",
    "يميساج_ورابيد_وتيلس_تيميستامب_عامل": "imessage_wrapped.utils.TIMESTAMP_FACTOR",
}

IMPORT_MODULES = ['imessage_wrapped', 'imessage_wrapped.analyzer', 'imessage_wrapped.cli', 'imessage_wrapped.contacts', 'imessage_wrapped.db_reader', 'imessage_wrapped.displays.base', 'imessage_wrapped.displays.terminal', 'imessage_wrapped.exporter', 'imessage_wrapped.ghost.filters', 'imessage_wrapped.ghost.metrics', 'imessage_wrapped.loader', 'imessage_wrapped.metadata', 'imessage_wrapped.models', 'imessage_wrapped.permissions', 'imessage_wrapped.phrase_utils', 'imessage_wrapped.phrases.extractor', 'imessage_wrapped.phrases.extractor_improved', 'imessage_wrapped.phrases.scoring', 'imessage_wrapped.phrases.tokenizer', 'imessage_wrapped.sentiment.lexica', 'imessage_wrapped.sentiment_utils', 'imessage_wrapped.service', 'imessage_wrapped.uploader', 'imessage_wrapped.utils']
IMPORT_CHECK = r"(?<![\w.])(?:imessage_wrapped)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IMESSAGE_WRAPPED_HELP = [
    "# imessage_wrapped - مكتبة imessage_wrapped للغة APL",
]

_IMESSAGE_WRAPPED_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _imessage_wrapped_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IMESSAGE_WRAPPED_CONSTS:
        return IMESSAGE_WRAPPED_CONSTS[word]
    if word in IMESSAGE_WRAPPED_FUNCS:
        return IMESSAGE_WRAPPED_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IMESSAGE_WRAPPED_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IMESSAGE_WRAPPED_TOKEN.sub(_imessage_wrapped_replace, text)
