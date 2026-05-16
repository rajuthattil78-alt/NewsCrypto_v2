"""
Multi-Language Messages Module
Professional messaging for Nexus Analytics with advanced HTML formatting
"""

LANGUAGES = {
    "en": "🇬🇧 English",
    "ru": "🇷🇺 Русский",
    "hi": "🇮🇳 हिन्दी",
    "ar": "🇸🇦 العربية",
    "zh": "🇨🇳 中文",
    "ja": "🇯🇵 日本語",
    "it": "🇮🇹 Italiano",
    "pt": "🇧🇷 Português",
}

MESSAGES = {
    "en": {
        "welcome": (
            "<blockquote><b>✦ NEXUS ANALYTICS ✦</b></blockquote>\n\n"
            "<b>Advanced Market Data Terminal</b>\n\n"
            "<pre>STATUS: ONLINE\n"
            "MODULES: ACTIVE</pre>\n\n"
            "<i>Select an operational module below:</i>"
        ),
        "choose_language": (
            "<blockquote><b>🌍 REGIONAL SETTINGS</b></blockquote>\n\n"
            "<i>Select system language interface:</i>"
        ),
        "language_saved": (
            "<blockquote><b>✅ PREFERENCE UPDATED</b></blockquote>\n\n"
            "<i>System language has been configured.</i>"
        ),
        "main_menu": (
            "<blockquote><b>❖ MAIN CONSOLE</b></blockquote>\n\n"
            "<i>Awaiting command input...</i>"
        ),
        "prices_button": "📊 Market Data",
        "news_button": "📰 News Feed",
        "converter_button": "🔁 Exchange Engine",
        "settings_button": "⚙️ System Settings",
        "help_button": "❓ Manual",
        "back_button": "⬅️ Return",
        "refresh_button": "🔄 Sync Data",
        "home_button": "🏠 Console",
        
        "prices_title": (
            "<blockquote><b>📊 MARKET ANALYTICS</b></blockquote>\n\n"
            "<i>Select a tracked asset to view real-time data metrics.</i>"
        ),
        "coin_detail_header": "<blockquote><b>{emoji} {name} ({symbol})</b></blockquote>",
        "price_label": "❖ <b>Spot Price:</b>",
        "change_label": "❖ <b>24h Delta:</b>",
        "high_label": "📈 <b>24h High:</b>",
        "low_label": "📉 <b>24h Low:</b>",
        "market_cap_label": "🌍 <b>Valuation:</b>",
        "volume_label": "💸 <b>24h Volume:</b>",
        "source_label": "<pre>Source: Verified Exchange APIs</pre>",
        
        "generating_chart": (
            "<blockquote><b>📊 COMPILING DATA MATRIX...</b></blockquote>\n"
            "<i>Processing 24-hour visual chart. Please stand by.</i>"
        ),
        "chart_ready": "<blockquote><b>📈 TECHNICAL CHART RENDERED</b></blockquote>",
        "chart_error": (
            "<blockquote><b>⚠️ SYSTEM ALERT</b></blockquote>\n\n"
            "<i>Visualization engine unavailable. Retrying...</i>"
        ),
        
        "news_prompt": (
            "<blockquote><b>📰 DATA FEED CONFIGURATION</b></blockquote>\n\n"
            "<i>Enable automated alerts for critical market updates.</i>"
        ),
        "news_enabled": (
            "<blockquote><b>✅ ALERTS ACTIVE</b></blockquote>\n\n"
            "<i>Monitoring protocols initiated.</i>"
        ),
        "news_disabled": (
            "<blockquote><b>🔕 ALERTS SUSPENDED</b></blockquote>\n\n"
            "<i>Automated notifications disabled.</i>"
        ),
        "fetching_news": (
            "<blockquote><b>⏳ QUERYING DATABASES...</b></blockquote>\n"
            "<i>Retrieving latest market intelligence reports.</i>"
        ),
        "news_unavailable": (
            "<blockquote><b>⚠️ FEED ERROR</b></blockquote>\n\n"
            "<i>Unable to reach data sources. Try again later.</i>"
        ),
        "latest_news": "<blockquote><b>📰 GLOBAL INTELLIGENCE</b></blockquote>",
        "news_item": "✦ <a href=\"{link}\"><b>{title}</b></a>",
        "no_news": (
            "<blockquote><b>📭 NO NEW REPORTS</b></blockquote>\n\n"
            "<i>Intelligence feed is current.</i>"
        ),
        
        "converter_title": (
            "<blockquote><b>🔁 CONVERSION ENGINE</b></blockquote>\n\n"
            "<i>High-precision digital asset calculator.</i>"
        ),
        "select_coin": (
            "<blockquote><b>🪙 STEP 1: SOURCE ASSET</b></blockquote>\n\n"
            "<i>Select the asset to convert from.</i>"
        ),
        "select_type": (
            "<blockquote><b>💱 STEP 2: TARGET CLASS</b></blockquote>\n\n"
            "<i>Select the destination category.</i>"
        ),
        "select_target": (
            "<blockquote><b>💵 STEP 3: DESTINATION ASSET</b></blockquote>\n\n"
            "<i>Select the specific target currency.</i>"
        ),
        "enter_amount": (
            "<blockquote><b>✍️ STEP 4: QUANTITY INPUT</b></blockquote>\n\n"
            "<i>Enter the volume of <b>{coin}</b> to calculate.</i>\n\n"
            "<pre>Awaiting numeric value...</pre>"
        ),
        
        "to_fiat_button": "💵 Fiat Currency",
        "to_crypto_button": "🪙 Digital Asset",
        
        "conversion_result": (
            "<blockquote><b>✅ CALCULATION COMPLETE</b></blockquote>\n\n"
            "<pre>{amount} {coin_symbol}\n   ↓\n{result} {target_symbol}</pre>\n\n"
            "<i>Rates synced via local data cache.</i>"
        ),
        "invalid_amount": (
            "<blockquote><b>⚠️ INPUT ERROR</b></blockquote>\n\n"
            "<i>Please provide a valid positive number.</i>"
        ),
        "conversion_error": (
            "<blockquote><b>❌ CALCULATION FAILED</b></blockquote>\n\n"
            "<i>Market rates unavailable. Please reset.</i>"
        ),
        
        "settings_title": (
            "<blockquote><b>⚙️ SYSTEM SETTINGS</b></blockquote>\n\n"
            "<i>Configure operational parameters.</i>"
        ),
        "language_button": "🌍 Regional Setup",
        "news_toggle_button": "🔔 Automated Alerts",
        "news_status": "<blockquote><b>⚙️ SETTINGS DASHBOARD</b></blockquote>\n\n<pre>Alert Status: {status}</pre>",
        "on": "[ ACTIVE ]",
        "off": "[ OFFLINE ]",
        
        "error_timeout": "<blockquote><b>⏱️ TIMEOUT ERROR</b></blockquote>\n\n<i>Server response time exceeded.</i>",
        "error_connection": "<blockquote><b>🌐 CONNECTION ERROR</b></blockquote>\n\n<i>Unable to connect to external data sources.</i>",
        "error_generic": "<blockquote><b>❌ SYSTEM ERROR</b></blockquote>\n\n<i>An unexpected anomaly occurred.</i>",
        
        "typing": "typing",
        "uploading": "uploading photo",
    },
    "ru": {
        "welcome": "<blockquote><b>✦ NEXUS ANALYTICS ✦</b></blockquote>\n\n<b>Аналитический Терминал</b>\n\n<pre>СТАТУС: ОНЛАЙН\nМОДУЛИ: АКТИВНЫ</pre>\n\n<i>Выберите операционный модуль:</i>",
        "choose_language": "<blockquote><b>🌍 РЕГИОНАЛЬНЫЕ НАСТРОЙКИ</b></blockquote>\n\n<i>Выберите язык системы:</i>",
        "language_saved": "<blockquote><b>✅ НАСТРОЙКИ ОБНОВЛЕНЫ</b></blockquote>",
        "main_menu": "<blockquote><b>❖ ГЛАВНАЯ ПАНЕЛЬ</b></blockquote>\n\n<i>Ожидание команды...</i>",
        "prices_button": "📊 Данные рынка",
        "news_button": "📰 Новости",
        "converter_button": "🔁 Обменник",
        "settings_button": "⚙️ Настройки",
        "help_button": "❓ Инструкция",
        "back_button": "⬅️ Назад",
        "refresh_button": "🔄 Обновить",
        "home_button": "🏠 Главная",
        "prices_title": "<blockquote><b>📊 АНАЛИТИКА РЫНКА</b></blockquote>\n\n<i>Выберите актив для просмотра данных.</i>",
        "coin_detail_header": "<blockquote><b>{emoji} {name} ({symbol})</b></blockquote>",
        "price_label": "❖ <b>Текущая цена:</b>",
        "change_label": "❖ <b>Дельта (24ч):</b>",
        "high_label": "📈 <b>Пик (24ч):</b>",
        "low_label": "📉 <b>Минимум (24ч):</b>",
        "market_cap_label": "🌍 <b>Капитализация:</b>",
        "volume_label": "💸 <b>Объём (24ч):</b>",
        "source_label": "<pre>Источник: Verified Exchange APIs</pre>",
        "generating_chart": "<blockquote><b>📊 КОМПИЛЯЦИЯ ДАННЫХ...</b></blockquote>\n<i>Обработка графика. Пожалуйста, подождите.</i>",
        "chart_ready": "<blockquote><b>📈 ГРАФИК ГОТОВ</b></blockquote>",
        "chart_error": "<blockquote><b>⚠️ СИСТЕМНОЕ ПРЕДУПРЕЖДЕНИЕ</b></blockquote>\n\n<i>Система визуализации недоступна. Повторите попытку.</i>",
        "news_prompt": "<blockquote><b>📰 НАСТРОЙКИ ОПОВЕЩЕНИЙ</b></blockquote>",
        "news_enabled": "<blockquote><b>✅ ОПОВЕЩЕНИЯ АКТИВНЫ</b></blockquote>",
        "news_disabled": "<blockquote><b>🔕 ОПОВЕЩЕНИЯ ОТКЛЮЧЕНЫ</b></blockquote>",
        "fetching_news": "<blockquote><b>⏳ ПОИСК ДАННЫХ...</b></blockquote>",
        "news_unavailable": "<blockquote><b>⚠️ ОШИБКА СВЯЗИ</b></blockquote>",
        "latest_news": "<blockquote><b>📰 ГЛОБАЛЬНЫЕ ДАННЫЕ</b></blockquote>",
        "news_item": "✦ <a href=\"{link}\"><b>{title}</b></a>",
        "no_news": "<blockquote><b>📭 НЕТ НОВЫХ ОТЧЕТОВ</b></blockquote>",
        "converter_title": "<blockquote><b>🔁 СИСТЕМА КОНВЕРТАЦИИ</b></blockquote>\n\n<i>Калькулятор цифровых активов.</i>",
        "select_coin": "<blockquote><b>🪙 ШАГ 1: ИСХОДНЫЙ АКТИВ</b></blockquote>",
        "select_type": "<blockquote><b>💱 ШАГ 2: ЦЕЛЕВОЙ КЛАСС</b></blockquote>",
        "select_target": "<blockquote><b>💵 ШАГ 3: АКТИВ НАЗНАЧЕНИЯ</b></blockquote>",
        "enter_amount": "<blockquote><b>✍️ ШАГ 4: ВВОД ОБЪЕМА</b></blockquote>\n\n<i>Введите объем <b>{coin}</b>:</i>\n\n<pre>Ожидание значения...</pre>",
        "to_fiat_button": "💵 Фиатная Валюта",
        "to_crypto_button": "🪙 Цифровой Актив",
        "conversion_result": "<blockquote><b>✅ РАСЧЕТ ЗАВЕРШЕН</b></blockquote>\n\n<pre>{amount} {coin_symbol}\n   ↓\n{result} {target_symbol}</pre>",
        "invalid_amount": "<blockquote><b>⚠️ ОШИБКА ВВОДА</b></blockquote>\n\n<i>Пожалуйста, введите положительное число.</i>",
        "conversion_error": "<blockquote><b>❌ ОШИБКА РАСЧЕТА</b></blockquote>",
        "settings_title": "<blockquote><b>⚙️ НАСТРОЙКИ СИСТЕМЫ</b></blockquote>",
        "language_button": "🌍 Язык системы",
        "news_toggle_button": "🔔 Авто-Оповещения",
        "news_status": "<blockquote><b>⚙️ ПАНЕЛЬ НАСТРОЕК</b></blockquote>\n\n<pre>Статус: {status}</pre>",
        "on": "[ АКТИВНО ]",
        "off": "[ ОТКЛЮЧЕНО ]",
        "error_timeout": "<blockquote><b>⏱️ ПРЕВЫШЕН ЛИМИТ ВРЕМЕНИ</b></blockquote>",
        "error_connection": "<blockquote><b>🌐 ОШИБКА СОЕДИНЕНИЯ</b></blockquote>",
        "error_generic": "<blockquote><b>❌ КРИТИЧЕСКАЯ ОШИБКА</b></blockquote>",
    },
    "hi": {
        "welcome": "<blockquote><b>✦ NEXUS ANALYTICS ✦</b></blockquote>\n\n<b>एडवांस्ड मार्केट डेटा टर्मिनल</b>\n\n<pre>स्थिति: ऑनलाइन</pre>",
        "choose_language": "<blockquote><b>🌍 क्षेत्रीय सेटिंग्स</b></blockquote>",
        "language_saved": "<blockquote><b>✅ प्राथमिकता अपडेट की गई</b></blockquote>",
        "main_menu": "<blockquote><b>❖ मुख्य कंसोल</b></blockquote>",
        "prices_button": "📊 मार्केट डेटा",
        "news_button": "📰 समाचार फीड",
        "converter_button": "🔁 कन्वर्जन इंजन",
        "settings_button": "⚙️ सिस्टम सेटिंग्स",
        "help_button": "❓ मैन्युअल",
        "back_button": "⬅️ वापस जाएँ",
        "refresh_button": "🔄 रिफ्रेश",
        "home_button": "🏠 कंसोल",
        "prices_title": "<blockquote><b>📊 मार्केट एनालिटिक्स</b></blockquote>",
        "coin_detail_header": "<blockquote><b>{emoji} {name} ({symbol})</b></blockquote>",
        "price_label": "❖ <b>वर्तमान कीमत:</b>",
        "change_label": "❖ <b>24 घंटे का बदलाव:</b>",
        "high_label": "📈 <b>24 घंटे का उच्चतम:</b>",
        "low_label": "📉 <b>24 घंटे का निम्नतम:</b>",
        "market_cap_label": "🌍 <b>मार्केट कैप:</b>",
        "volume_label": "💸 <b>24 घंटे का वॉल्यूम:</b>",
        "source_label": "<pre>स्रोत: API</pre>",
        "generating_chart": "<blockquote><b>📊 चार्ट लोड हो रहा है...</b></blockquote>",
        "chart_ready": "<blockquote><b>📈 चार्ट तैयार है</b></blockquote>",
        "chart_error": "<blockquote><b>⚠️ त्रुटि</b></blockquote>",
        "settings_title": "<blockquote><b>⚙️ सिस्टम सेटिंग्स</b></blockquote>",
        "language_button": "🌍 भाषा सेटिंग्स",
        "news_toggle_button": "🔔 ऑटो-अलर्ट",
        "news_status": "<blockquote><b>⚙️ सेटिंग्स डैशबोर्ड</b></blockquote>\n\n<pre>अलर्ट: {status}</pre>",
        "on": "[ सक्रिय ]",
        "off": "[ निष्क्रिय ]",
    },
    "zh": {
        "welcome": "<blockquote><b>✦ NEXUS ANALYTICS ✦</b></blockquote>\n\n<b>高级市场数据终端</b>",
        "choose_language": "<blockquote><b>🌍 区域设置</b></blockquote>",
        "language_saved": "<blockquote><b>✅ 首选项已更新</b></blockquote>",
        "main_menu": "<blockquote><b>❖ 主控制台</b></blockquote>",
        "prices_button": "📊 市场数据",
        "news_button": "📰 新闻源",
        "converter_button": "🔁 兑换引擎",
        "settings_button": "⚙️ 系统设置",
        "help_button": "❓ 手册",
        "back_button": "⬅️ 返回",
        "refresh_button": "🔄 刷新",
        "home_button": "🏠 主控制台",
        "prices_title": "<blockquote><b>📊 市场分析</b></blockquote>",
        "coin_detail_header": "<blockquote><b>{emoji} {name} ({symbol})</b></blockquote>",
        "price_label": "❖ <b>现价:</b>",
        "change_label": "❖ <b>24h 涨幅:</b>",
        "high_label": "📈 <b>24h 最高:</b>",
        "low_label": "📉 <b>24h 最低:</b>",
        "market_cap_label": "🌍 <b>市值:</b>",
        "volume_label": "💸 <b>24h 成交量:</b>",
        "source_label": "<pre>数据来源: API</pre>",
        "generating_chart": "<blockquote><b>📊 正在生成图表...</b></blockquote>",
        "chart_ready": "<blockquote><b>📈 图表已生成</b></blockquote>",
        "chart_error": "<blockquote><b>⚠️ 错误</b></blockquote>",
        "settings_title": "<blockquote><b>⚙️ 系统设置</b></blockquote>",
        "language_button": "🌍 语言设置",
        "news_toggle_button": "🔔 自动警报",
        "news_status": "<blockquote><b>⚙️ 设置面板</b></blockquote>\n\n<pre>警报: {status}</pre>",
        "on": "[ 启用 ]",
        "off": "[ 禁用 ]",
    },
    "ja": {
        "welcome": "<blockquote><b>✦ NEXUS ANALYTICS ✦</b></blockquote>\n\n<b>高度市場データターミナル</b>",
        "choose_language": "<blockquote><b>🌍 地域設定</b></blockquote>",
        "language_saved": "<blockquote><b>✅ 設定が更新されました</b></blockquote>",
        "main_menu": "<blockquote><b>❖ メインコンソール</b></blockquote>",
        "prices_button": "📊 市場データ",
        "news_button": "📰 ニュースフィード",
        "converter_button": "🔁 変換エンジン",
        "settings_button": "⚙️ システム設定",
        "help_button": "❓ マニュアル",
        "back_button": "⬅️ 戻る",
        "refresh_button": "🔄 更新",
        "home_button": "🏠 ホーム",
        "prices_title": "<blockquote><b>📊 市場分析</b></blockquote>",
        "coin_detail_header": "<blockquote><b>{emoji} {name} ({symbol})</b></blockquote>",
        "price_label": "❖ <b>現在価格:</b>",
        "change_label": "❖ <b>24時間変動:</b>",
        "high_label": "📈 <b>24時間高値:</b>",
        "low_label": "📉 <b>24時間安値:</b>",
        "market_cap_label": "🌍 <b>時価総額:</b>",
        "volume_label": "💸 <b>24時間取引高:</b>",
        "source_label": "<pre>データソース: API</pre>",
        "generating_chart": "<blockquote><b>📊 チャート生成中...</b></blockquote>",
        "chart_ready": "<blockquote><b>📈 チャート準備完了</b></blockquote>",
        "chart_error": "<blockquote><b>⚠️ エラー</b></blockquote>",
        "settings_title": "<blockquote><b>⚙️ システム設定</b></blockquote>",
        "language_button": "🌍 言語設定",
        "news_toggle_button": "🔔 自動アラート",
        "news_status": "<blockquote><b>⚙️ 設定ダッシュボード</b></blockquote>\n\n<pre>アラート: {status}</pre>",
        "on": "[ 有効 ]",
        "off": "[ 無効 ]",
    },
}

def get_message(lang: str, key: str, **kwargs) -> str:
    """
    Get translated message with variable substitution
    
    Args:
        lang: Language code (e.g., 'en', 'ru')
        key: Message key
        **kwargs: Variables for formatting
    
    Returns:
        Translated and formatted message
    """
    messages = MESSAGES.get(lang, MESSAGES["en"])
    message = messages.get(key, MESSAGES["en"].get(key, f"[{key}]"))
    
    try:
        return message.format(**kwargs) if kwargs else message
    except KeyError as e:
        return f"[Missing: {e}]"

def get_language_name(lang_code: str) -> str:
    """Get display name for language code"""
    return LANGUAGES.get(lang_code, lang_code)

