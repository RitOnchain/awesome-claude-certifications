<sub>Неофициальный русский перевод гайда [@RitOnchain](https://x.com/RitOnchain) из репозитория [awesome-claude-certifications](https://github.com/RitOnchain/awesome-claude-certifications) (коммит `e4dae76`, дата перевода: 2026-12-15). Текст распространяется по лицензии [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Гайд не связан с Anthropic и не одобрен ею.</sub>

**[🏠 Главная](../README.md)** · **[🧭 Начало](../start-here.md)** · **[📝 Экзамены](README.md)** · **[🏅 Бейджи](../badges/README.md)** · **[🎓 Бесплатные курсы](../free-courses.md)** · **[📋 Правила экзаменов](../exam-rules.md)** · **[💬 Советы](../community-tips.md)**

# Claude Certified Architect - Foundations (CCAR-F)

> Для архитекторов решений, которые проектируют продакшен-приложения на базе Claude.

[![Be my tutor](https://img.shields.io/badge/Be_my_tutor-d97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Be%20my%20tutor%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20First%20ask%20me%205%20quick%20questions%20to%20find%20my%20level.%20Then%20teach%20me%20one%20exam%20domain%20at%20a%20time%20in%20simple%20words%20with%20real%20work%20examples%2C%20and%20quiz%20me%20after%20each%20one.%20Do%20not%20use%20real%20exam%20questions%3B%20write%20your%20own%20in%20the%20same%20style.%20Please%20answer%20in%20Russian.) [![Build my study plan](https://img.shields.io/badge/Build_my_study_plan-d97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Build%20me%20a%20week-by-week%20study%20plan%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Ask%20me%20my%20background%2C%20how%20many%20hours%20per%20week%20I%20have%20and%20my%20exam%20date%20first.%20Then%20give%20a%20plan%20with%20free%20Claude%20Academy%20courses%2C%20hands-on%20practice%20tasks%20and%20a%20checkpoint%20for%20each%20week.%20Please%20answer%20in%20Russian.) [![Give me a mock test](https://img.shields.io/badge/Give_me_a_mock_test-d97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Give%20me%20a%20timed%20mock%20test%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam%3A%2010%20scenario-based%20multiple-choice%20questions%20weighted%20by%20the%20official%20exam%20domains%2C%20one%20at%20a%20time.%20Do%20not%20reveal%20answers%20until%20I%20finish%2C%20then%20score%20me%20by%20domain%20and%20tell%20me%20what%20to%20study%20next.%20Write%20original%20questions%20only.%20Please%20answer%20in%20Russian.)

| <img src="../../assets/img/image4.png" width="225"> | <img src="../../assets/img/image19.png" width="225"> | <img src="../../assets/img/image20.jpg" width="225"> |
|---|---|---|
| Бейдж Credly | Иллюстрация роли архитектора | Карточка в каталоге подготовки |

<sub>Официальные материалы для Architect - Foundations — первой сертификации Claude (запущена 12 марта 2026 года).</sub>

## Коротко о главном

| **Код экзамена** | CCAR-F (в ранних постах часто писали «CCA-F») |
|---|---|
| **Уровень** | Foundations |
| **Вопросов** | 60 |
| **Структура** | 4 сценария выбираются случайно из банка на 6; каждый сценарий объединяет серию вопросов |
| **Формат заданий** | Вопросы с выбором ответа на основе сценариев |
| **Время** | 120 минут (2.0 мин на вопрос) |
| **Проходной балл** | 720 / 1 000 |
| **Стоимость** | \$125 USD (при регистрации до 30 июня 2026 года было \$99) |
| **Требования** | Нет. Идеальный кандидат: от 6 месяцев опыта работы с Claude API ([Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api)), Agent SDK, Claude Code и MCP (протокол подключения внешних инструментов и данных). |
| **Срок действия** | 12 месяцев (сертификаты, полученные до 30 июня 2026 года по старому правилу о 6 месяцах, продлены до 12 месяцев) |
| **Уровень партнёрства** | Засчитывается в требования к уровню партнёрства |
| **Гайд экзамена** | [v1.2, действует с декабря 2026 (PDF)](https://cc.sj-cdn.net/instructor/34hhd92iyp94a0gtbr15cy5jk/public/1796944047/Claude+Certified+Architect+-+Foundations+Exam+Guide+%28v1.2%29.pdf) |
| **Бесплатная подготовка** | [Подготовительные курсы к CCAR-F](https://anthropic-partners.skilljar.com/page/claude-certified-architect-foundations-prep-courses) (7 курсов в стиле Claude Academy) |

## Для кого этот экзамен

Для архитекторов решений, которые проектируют и внедряют продакшен-приложения на базе Claude и принимают инженерные компромиссы: оркестрация (управление работой нескольких агентов или шагов) в Agent SDK, настройка Claude Code для команды, проектирование инструментов и MCP-ресурсов, надёжный структурированный вывод (structured output), управление контекстом при работе с длинными документами и передаче (handoff) диалога или задачи, интеграция с CI/CD, а также проектирование эскалации и надёжности. Вопросы строятся на реалистичных сценариях использования у клиентов. Навыки в Credly: AI System Design, Claude Agent SDK, Claude Code configuration, Context Management, Generative AI Architecture, LLMs, Multi-Agent Orchestration, Production reliability, Prompt Engineering, Structured output, Tool & MCP design.

## Структура экзамена (blueprint)

| **\#** | **Домен** | **Вес** | **Примерно вопросов (из 60)** |
|---|---|---|---|
| 1 | Agentic Architecture & Orchestration (агентная архитектура и оркестрация) | 27% | 16 |
| 2 | Tool Design & MCP Integration (проектирование инструментов и интеграция MCP) | 18% | 11 |
| 3 | Claude Code Configuration & Workflows (настройка и рабочие процессы Claude Code) | 20% | 12 |
| 4 | Prompt Engineering & Structured Output (инженерия промптов и структурированный вывод) | 20% | 12 |
| 5 | Context Management & Reliability (управление контекстом и надёжность) | 15% | 9 |

## Шесть экзаменационных сценариев (тебе попадутся четыре)

| **Сценарий** | **Контекст** | **Основные домены** | **К чему быть готовым** |
|---|---|---|---|
| 1\. Агент службы поддержки (Customer Support Resolution Agent) | Агент на Agent SDK с MCP-инструментами `get_customer`, `lookup_order`, `process_refund`, `escalate_to_human`; цель — 80%+ решений при первом обращении при корректной эскалации. | Agentic Architecture; Tool Design & MCP; Context & Reliability | Программная проверка предусловий (prerequisite gate) перед возвратом средств; качество описаний инструментов; критерии эскалации с примерами прямо в промпте (few-shot); структурированная передача оператору; хуки (hooks: код, который гарантированно срабатывает на событие агента, например до или после вызова инструмента) для лимитов возврата. |
| 2\. Генерация кода с Claude Code (Code Generation with Claude Code) | Команда использует Claude Code для генерации, рефакторинга, отладки и документации с пользовательскими слэш-командами, `CLAUDE.md` и выбором режима планирования — plan mode. | Claude Code Config; Context & Reliability | Где хранятся файлы (уровень проекта и пользователя), правила с glob-шаблонами путей, frontmatter (YAML-шапка файла) для Skill (набор инструкций, который Claude Code подгружает по необходимости), выбор между plan mode и прямым выполнением, субагент `Explore`. |
| 3\. Мультиагентная исследовательская система (Multi-Agent Research System) | Координатор делегирует задачи субагентам поиска, анализа документов, синтеза и отчёта, формируя отчёты со ссылками на источники. | Agentic Architecture; Tool Design; Context & Reliability | Инструмент `Task` (инструмент для запуска субагентов), явная передача контекста, параллельный запуск, передача информации об ошибках (error propagation), привязка к источнику (provenance) и работа с противоречиями. |
| 4\. Продуктивность разработчика с Claude (Developer Productivity with Claude) | Инструмент на Agent SDK, который исследует кодовые базы, объясняет легаси-системы и генерирует шаблонный код через `Read`/`Write`/`Bash`/`Grep`/`Glob` и MCP-серверы. | Tool Design; Claude Code Config; Agentic Architecture | Выбор между `Grep`, `Glob` и `Read`/`Edit`, пошаговое исследование кода, MCP против встроенных инструментов, деградация контекста в длинных сессиях. |
| 5\. Claude Code для CI (Claude Code for Continuous Integration) | Claude Code в CI для автоматического ревью, генерации тестов и комментариев к PR с минимумом ложных срабатываний. | Claude Code Config; Prompt Engineering & Structured Output | Флаг `-p`, `--output-format json` + `--json-schema`, чёткие критерии ревью, независимый экземпляр ревьюера, фильтрация уже найденных замечаний, пакетный режим против синхронного. |
| 6\. Извлечение структурированных данных (Structured Data Extraction) | Извлечение данных из неструктурированных документов, валидация по JSON Schema, обработка крайних случаев, передача в смежные системы. | Prompt Engineering & Structured Output; Context & Reliability | `tool_use` со схемами, nullable-поля (могут быть `null`), перечисления (`enum`) со значениями `other`/`unclear`, повторная попытка (ретрай) с текстом ошибки валидации, Batch API, проверка человеком по порогу уверенности. |

Так как на экзамене выпадут только четыре сценария из шести, готовься ко всем шести. Каждый сценарий — это единая история для блока из 10–20 вопросов, поэтому один раз внимательно прочитай вводные условия и держи в голове все ограничения (целевые метрики, инструменты, SLA).

## Все 30 проверяемых навыков (task statements): ключевые концепции

Краткое изложение своими словами на основе официальных списков знаний и умений. Используй этот раздел как чек-лист: ты должен уметь объяснить каждую строку и распознать её антипаттерн в вариантах ответа.

### Domain 1. Agentic Architecture & Orchestration (27%)

| **Проверяемый навык** | **Что нужно знать и уметь** |
|---|---|
| 1.1 Агентные циклы | Цикл: отправить запрос, проверить `stop_reason`, выполнить запрошенный инструмент, добавить `tool_result`, повторить. Продолжать при `"tool_use"`, останавливаться при `"end_turn"`. Антипаттерны: парсить текст ответа модели для решения об остановке, задавать произвольный лимит итераций как главное правило остановки, считать «завершением» любой текстовый ответ ассистента. |
| 1.2 Оркестрация «координатор — субагенты» | Схема «координатор и субагенты» (hub-and-spoke): координатор маршрутизирует всё общение, обрабатывает ошибки и собирает итоговый ответ. Субагенты не наследуют историю диалога координатора. Координатор решает, каких субагентов вызвать для запроса, делит область задач во избежание дублей и работает в цикле (найти пробелы, перепоручить, пересобрать ответ). Опасайся слишком узкой декомпозиции задачи, которая не покрывает широкую тему. |
| 1.3 Вызов субагентов и передача контекста | Субагенты запускаются инструментом `Task`; в `allowedTools` координатора должен быть `"Task"`. Передавай всё нужное субагенту явно в его промпте (предыдущие находки, источники). Используй структурированные форматы, разделяющие контент и метаданные (URL, документ, страница). Распараллеливай работу, отправляя несколько вызовов `Task` в одном ответе. `AgentDefinition` хранит описание, системный промпт и ограничения по инструментам. Сессии на базе `fork` позволяют исследовать альтернативы от общей базовой точки. Ставь субагентам цели и критерии качества, а не пошаговые скрипты. |
| 1.4 Принудительные проверки и передача управления | Программное принуждение (хуки, программные проверки предусловий) надёжнее инструкций в промпте там, где соблюдение правил обязательно (например, проверка личности перед возвратом). Дели запросы с несколькими проблемами на части, исследуй их параллельно, затем отвечай одним сообщением. При эскалации передача (handoff) оператору должна содержать структурированную сводку (ID клиента, первопричина, сумма, рекомендуемое действие), так как человек может не видеть полную переписку. |
| 1.5 Хуки Agent SDK | Хуки `PostToolUse` нормализуют неаккуратный вывод инструментов (метки времени, коды статусов) до того, как его увидит модель. Перехват перед вызовом блокирует нарушения политик (например, возвраты сверх лимита) и перенаправляет на эскалацию. Хуки детерминированны; промпты вероятностны. |
| 1.6 Декомпозиция задачи | Фиксированные цепочки промптов (prompt chaining) подходят для предсказуемых многоаспектных задач (сначала пофайловое ревью, затем кросс-файловый проход); динамическая адаптивная декомпозиция — для открытого исследования (построить карту системы, найти критичные области, составить план, адаптироваться). |
| 1.7 Сессии: возобновление и ветвление | Именованное возобновление через `--resume <name>`; `fork_session` для параллельных веток. Если файлы изменились, сообщи возобновлённой сессии, что именно поменялось. Если старые результаты инструментов устарели, начни новую сессию со структурированной сводкой вместо возобновления. |

### Domain 2. Tool Design & MCP Integration (18%)

| **Проверяемый навык** | **Что нужно знать и уметь** |
|---|---|
| 2.1 Интерфейсы инструментов | Описания — главный сигнал для выбора инструмента. Указывай входные параметры, примеры запросов, крайние случаи и когда инструмент НЕ нужно использовать. Пересекающиеся имена или описания вызывают неверную маршрутизацию: переименовывай и разделяй общие инструменты на узкоспециализированные. Проверяй системный промпт на слова, которые смещают выбор инструментов. |
| 2.2 Структурированные ошибки MCP | Используй флаг MCP `isError`. Возвращай `errorCategory` (`transient` / `validation` / `business` / `permission`), флаг `isRetryable` и понятное сообщение. Общее `"operation failed"` мешает правильно восстановиться. Отличай ошибку доступа от корректного пустого результата. Локально обрабатывай временные сбои; наверх передавай только то, что не удалось исправить, вместе с частичными результатами. |
| 2.3 Распределение инструментов и `tool_choice` | Слишком много инструментов (например, 18 вместо 4–5) ухудшает выбор. Давай каждому субагенту только нужные для его роли инструменты, плюс узкие кросс-ролевые инструменты для частых задач. Значения `tool_choice`: `"auto"` (может ответить текстом), `"any"` (обязан вызвать какой-то инструмент), принудительный `{"type":"tool","name":...}` (обязан вызвать конкретный инструмент, например сначала выполнить `extract_metadata`). |
| 2.4 MCP-серверы в Claude Code и агентах | Уровень проекта: `.mcp.json` в репозитории (общий для команды). Уровень пользователя: `~/.claude.json` (личный / экспериментальный). Используй подстановку переменных окружения (например, `${GITHUB_TOKEN}`) вместо коммита секретов. Инструменты всех настроенных серверов доступны одновременно. MCP-ресурсы отдают каталоги (схемы, документацию), сокращая число разведочных вызовов. Для типовых систем (например, Jira) бери серверы сообщества; для специфичных рабочих процессов команды пиши свои. Улучшай описания MCP-инструментов, чтобы агент не скатывался в `Grep`. |
| 2.5 Встроенные инструменты | `Grep` — поиск по содержимому файлов; `Glob` — поиск файлов по шаблону имени; `Read`/`Write` — чтение и запись файлов целиком; `Edit` — точечная правка с привязкой к уникальному фрагменту (при неуникальной привязке откатывайся к `Read` + `Write`). Собирай понимание кодовой базы постепенно: найди точки входа через `Grep`, затем иди по импортам через `Read`. |

### Domain 3. Claude Code Configuration & Workflows (20%)

| **Проверяемый навык** | **Что нужно знать и уметь** |
|---|---|
| 3.1 Иерархия `CLAUDE.md` | Уровень пользователя (`~/.claude/CLAUDE.md`, личный, не передаётся команде), уровень проекта (`.claude/CLAUDE.md` или `CLAUDE.md` в корне, общий для команды через git), файлы на уровне директорий. `@import` для подключения тематических файлов; `.claude/rules/` для файлов с правилами по темам. Команда `/memory` показывает, какие файлы памяти загружены. Классическая ошибка: правило команды положили на уровень пользователя, и новые коллеги его не получают. |
| 3.2 Слэш-команды и Skill | Команды проекта лежат в `.claude/commands/` (общие); личные — в `~/.claude/commands/`. Skill хранятся в `.claude/skills/<name>/SKILL.md` с frontmatter: `context: fork` (запуск в изоляции, не засоряет основной контекст), `allowed-tools` (ограничение инструментов), `argument-hint` (подсказка параметров). Skill — это рабочие инструкции по запросу; `CLAUDE.md` — стандарты, загружаемые всегда. Личные варианты кладутся в `~/.claude/skills/` под другим именем. |
| 3.3 Правила с привязкой к путям | Файлы в `.claude/rules/` с YAML-шапкой `paths: ["glob/**/*"]` загружаются только при редактировании подходящих файлов (например, `**/*.test.tsx`). Для соглашений, разбросанных по разным папкам, это лучше, чем `CLAUDE.md` в каждой директории. |
| 3.4 Plan mode против прямого выполнения | Plan mode (режим планирования) нужен для крупных, многофайловых, архитектурных задач или задач с выбором варианта (например, миграция десятков файлов); прямое выполнение — для понятных локальных правок. Субагент `Explore` изолирует многословный поиск по коду. Частый паттерн: сначала план, потом выполнение. |
| 3.5 Итеративное уточнение | Давай 2–3 конкретных примера ввода/вывода, если текстовые правила понимаются неверно; итерация через тесты (напиши тесты, передай ошибки падений); паттерн интервью (дай Claude сначала задать уточняющие вопросы); объединяй связанные между собой проблемы в одном сообщении, а независимые чини последовательно. |
| 3.6 Claude Code в CI/CD | Используй `-p` / `--print` для неинтерактивного запуска (иначе процесс зависнет). `--output-format json` вместе с `--json-schema` даёт машинно-читаемые находки (например, для инлайн-комментариев в PR). Стандарты тестирования и фикстуры выноси в `CLAUDE.md`. Код должна ревьюить независимая сессия, а не та, что его написала. При повторных запусках передавай прошлые находки и проси сообщать только о новых или неисправленных; передавай существующие тесты, чтобы избежать дубликатов. |

### Domain 4. Prompt Engineering & Structured Output (20%)

| **Проверяемый навык** | **Что нужно знать и уметь** |
|---|---|
| 4.1 Чёткие критерии | Конкретные категориальные критерии («отмечай только когда комментарий противоречит коду») работают лучше расплывчатых («будь осторожен», «только при высокой уверенности»). Категории с высоким уровнем ложных срабатываний убивают доверие: временно отключай их, пока чинишь промпт. Задавай уровни серьёзности с примерами кода. |
| 4.2 Примеры прямо в промпте (few-shot) | Самый действенный способ исправить нестабильный формат или суждения: 2–4 точечных примера, особенно для спорных случаев, показывающих, почему один выбор лучше других. Помогают обобщению и снижают галлюцинации при извлечении данных из разнородных документов. |
| 4.3 Структурированный вывод через `tool_use` | При `strict: true` входные данные инструмента соответствуют схеме. Фактические значения сверяй с документом. Если модель поддерживает принудительный вызов, задай `tool_choice.type` равным `any`, чтобы Claude выбрал инструмент, или `tool` с полем `name`, чтобы указать конкретный инструмент. Необязательное поле можно пропустить. Если поле допускает `null`, ключ можно сохранить даже при отсутствии значения. В `enum` добавляй `"unclear"` и `"other"` + строковое поле для деталей. |
| 4.4 Валидация и циклы повторных попыток | Повторяй запрос (ретрай), добавляя конкретную ошибку валидации (плюс исходный документ и неудачное извлечение). Повторные попытки не помогут, если информации нет в источнике. Добавляй поля вроде `detected_pattern` для анализа обратной связи, а также `calculated_total` рядом с `stated_total` и `conflict_detected` для самопроверки. |
| 4.5 Пакетная обработка (Batch processing) | Message Batches API: ~50% дешевле, окно выполнения до 24 часов, без гарантии задержки (latency), без многошагового вызова инструментов внутри одного запроса, `custom_id` для сопоставления запросов и ответов. Используй для ночных/еженедельных задач, а не для блокирующих проверок перед мёржем. Повторно отправляй только сбои (по `custom_id`), разбивай слишком большие документы на части, отлаживай промпты на небольшой выборке до большого прогона, рассчитывай график отправки исходя из SLA. |
| 4.6 Многоэкземплярное и многопроходное ревью | Саморевью в той же сессии неэффективно (модель держится за собственные рассуждения). Используй для ревью независимый экземпляр. Разбивай крупные ревью на пофайловые проходы плюс кросс-файловый проход на интеграцию. Прикрепляй к находкам уровень уверенности для маршрутизации на проверку человеком. |

### Domain 5. Context Management & Reliability (15%)

| **Проверяемый навык** | **Что нужно знать и уметь** |
|---|---|
| 5.1 Сохранение критичной информации | Последовательное сжатие истории (progressive summarization) теряет числа, даты и обещания; мешает эффект lost in the middle (модель хуже учитывает середину длинного контекста); многословный вывод инструментов съедает контекст. Выноси ключевые факты в постоянный блок «case facts» (ключевые факты обращения), обрезай вывод инструментов до нужных полей, размещай главные сводки в начале с чёткими заголовками, требуй от субагентов структурированный возврат с метаданными. |
| 5.2 Эскалация и неоднозначность | Эскалируй при прямом запросе на человека (немедленно), при пробелах или исключениях в политике либо при отсутствии прогресса — а не по тональности текста или самооценке уверенности модели. Предлагай решить простые вопросы, признавая недовольство клиента. При нескольких совпадениях записей попроси дополнительный идентификатор вместо угадывания. |
| 5.3 Передача информации об ошибках в мультиагентных системах | Возвращай тип сбоя, попытку запроса, частичные результаты и альтернативы. Отличай таймауты от настоящих пустых результатов. Не возвращай молча пустой успех и не роняй весь процесс из-за одного сбоя. Помечай пробелы в покрытии при финальном синтезе. |
| 5.4 Исследование больших кодовых баз | В длинных сессиях ответы деградируют (становятся расплывчатыми «типовыми паттернами»). Используй файлы-черновики (scratchpad) для находок, субагентов для точечных вопросов, сводки между фазами, манифесты для восстановления после сбоев и `/compact`. |
| 5.5 Проверка человеком и калибровка уверенности | Общая точность (например, 97%) может скрывать слабые типы документов или поля. Используй стратифицированную случайную выборку по высокоуверенным результатам, калибровку уверенности (confidence calibration) на уровне полей по размеченным наборам и отправляй низкоуверенные или противоречивые случаи людям. |
| 5.6 Привязка к источнику и неопределённость | Сохраняй связь между утверждением и источником при каждом сжатии текста. Когда надёжные источники расходятся, сохраняй оба значения со ссылками. Фиксируй даты публикаций, чтобы разница во времени не воспринималась как противоречие. Отделяй хорошо подтверждённые факты от спорных; подбирай формат под тип данных (таблицы для финансов, текст для новостей). |

## Список технологий и границы программы (из приложения к гайду)

**Входит в экзамен (проверяется):** Agent SDK (определения агентов `AgentDefinition`, циклы, `stop_reason`, хуки, субагенты через инструмент `Task`, `allowedTools`); MCP (серверы, инструменты, ресурсы, `isError`, описания, `.mcp.json`, подстановка переменных окружения); Claude Code (иерархия `CLAUDE.md`, `.claude/rules` с `paths`, команды, frontmatter для Skill, plan mode, `/memory`, `/compact`, `--resume`, `fork_session`, субагент `Explore`); флаги CLI `-p`, `--output-format json`, `--json-schema`; Claude API (`tool_use`, `tool_choice`, причины остановки `stop_reason`, `max_tokens`, системные промпты); Message Batches; JSON Schema; валидация Pydantic; встроенные инструменты; few-shot; цепочки промптов; управление контекстом; управление сессиями; калибровка уверенности.

**Не входит в экзамен (не встретится):** дообучение (fine-tuning); авторизация API, биллинг и управление аккаунтом; глубокие детали конкретных языков или фреймворков; хостинг MCP-серверов (инфраструктура, сети, контейнеры); внутреннее устройство и обучение Claude; Constitutional AI / RLHF; эмбеддинги и внутреннее устройство векторных БД; computer use; работа с изображениями (vision); реализация стриминга / SSE; лимиты запросов (rate limits), квоты и расчёт стоимости; OAuth и ротация ключей; специфика облачных провайдеров; бенчмарки; детали реализации prompt caching (кэширования промптов) сверх знания о его существовании; детали токенизации.

> [!IMPORTANT]
> **Важный нюанс**
>
> Некоторые темы, не входящие в CCAR-F (стриминг, детали кэширования, облачные провайдеры, лимиты запросов), ПРОВЕРЯЮТСЯ на Developer - Foundations / Professional и Architect - Professional. Не переноси список исключений CCAR-F на другие экзамены.

## Официальная подготовка: семь рекомендованных бесплатных курсов

| **Курс** | **Зачем он нужен для CCAR-F** |
|---|---|
| [Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api) | Tool use, структурированный вывод, RAG, агенты, MCP, оценка промптов: основа доменов 1, 2 и 4 |
| [Claude Code in Action](https://academy.claude.com/courses/claude-code-in-action) | Длинные сессии, режимы разрешений, хуки, headless-запуски (неинтерактивный режим), GitHub Actions: домен 3 и сценарий 5 |
| [Introduction to Model Context Protocol](https://academy.claude.com/courses/introduction-to-model-context-protocol) | Создание серверов и клиентов; инструменты, ресурсы, промпты: домен 2 |
| [Claude 101](https://academy.claude.com/courses/claude-101) | Продуктовая терминология |
| [AI Fluency: Framework & Foundations](https://academy.claude.com/courses/ai-fluency-framework-foundations) | Логика делегирования и проверки, на которой строятся вопросы об эскалации |
| [Claude with Amazon Bedrock](https://academy.claude.com/courses/claude-with-amazon-bedrock) / [Claude on Google Cloud](https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai) | Та же программа по API на облачных платформах; опционально для CCAR-F |

> **1. Мультиинструментальный агент с логикой эскалации**: 3–4 MCP-инструмента (два намеренно похожих), цикл на основе `stop_reason`, структурированные ошибки (`errorCategory`, `isRetryable`), хук, блокирующий операции сверх порога, и тестовые сообщения с несколькими проблемами сразу.
>
> **2. Командный рабочий процесс в Claude Code**: проектный `CLAUDE.md`, `.claude/rules` с glob-шаблонами путей, проектный Skill с `context: fork` и `allowed-tools`, `.mcp.json` с подстановкой переменных окружения плюс личный сервер в `~/.claude.json`, а также эксперименты с plan mode против прямого выполнения.
>
> **3. Конвейер структурированного извлечения данных**: схема с обязательными, опциональными и nullable-полями и `enum` + `"other"`, цикл валидации и повторных попыток, few-shot-примеры для разнородных форматов, пакет на 100 документов с обработкой сбоев по `custom_id` и маршрутизация на проверку человеком по порогу уверенности.
>
> **4. Мультиагентный исследовательский конвейер**: координатор с `"Task"` в `allowedTools`, параллельные вызовы `Task`, структурированный вывод с полями `claim`/`evidence`/`source`/`date`, имитация таймаута субагента со структурированным контекстом ошибки и обработка противоречивых источников.

## План с нуля до экзамена (6 недель, ~8–10 часов в неделю)

- [ ] **Неделя 1:** Упражнение 1 (агентный цикл + инструменты + структурированные ошибки).
- [ ] **Неделя 2:** Закончить упражнение 1 (хуки, эскалация, сводка при передаче). Начать упражнение 4.
- [ ] **Неделя 3:** Упражнение 2 в реальном репозитории, плюс задача в CI с `-p` и `--json-schema`.
- [ ] **Неделя 4:** Добавить MCP-ресурсы и улучшенные описания в упражнения 1 и 2.
- [ ] **Неделя 5:** Упражнение 3 (извлечение + пакетная обработка + маршрутизация на проверку человеком). Закончить упражнение 4.
- [ ] **Неделя 6:** По памяти объяснить типичные ловушки каждого из шести сценариев.

## Практические вопросы (написаны для этого гайда; в стиле сценариев)

**Q1.** `Scenario 1` Logs show the support agent occasionally issues refunds of \$2,000 although policy caps automatic refunds at \$500 and the system prompt states the cap. What is the most effective change?

- **A.** Restate the cap in capital letters in the system prompt.
- **B.** Add a tool-call interception hook that blocks process_refund above \$500 and routes the case to escalate_to_human with a structured summary.
- **C.** Add few-shot examples of refusing large refunds.
- **D.** Lower the temperature.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Бизнес-правила, которые должны выполняться обязательно, требуют детерминированного контроля в коде; формулировки в промпте и примеры остаются вероятностными.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Logs%20show%20the%20support%20agent%20occasionally%20issues%20refunds%20of%20%242%2C000%20although%20policy%20caps%20automatic%20refunds%20at%20%24500%20and%20the%20system%20prompt%20states%20the%20cap.%20What%20is%20the%20most%20effective%20change%3F%20Options%3A%20A%29%20Restate%20the%20cap%20in%20capital%20letters%20in%20the%20system%20prompt.%20B%29%20Add%20a%20tool-call%20interception%20hook%20that%20blocks%20process_refund%20above%20%24500%20and%20routes%20the%20case%20to%20escalate_to_human%20with%20a%20structured%20summary.%20C%29%20Add%20few-shot%20examples%20of%20refusing%20large%20refunds.%20D%29%20Lower%20the%20temperature.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>


**Q2.** `Scenario 1` A customer writes: "I want to speak to a person now." The issue is a simple address change the agent could do. What should the agent do?

- **A.** Do the address change first, then offer a human.
- **B.** Escalate to a human immediately, as requested, with a handoff summary.
- **C.** Ask the customer to rate their frustration first.
- **D.** Explain that the agent can handle it and continue.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Прямой запрос на общение с человеком выполняется немедленно. (Предложить решение силами агента уместно, когда клиент раздражён, но ещё не потребовал человека.)

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20customer%20writes%3A%20%22I%20want%20to%20speak%20to%20a%20person%20now.%22%20The%20issue%20is%20a%20simple%20address%20change%20the%20agent%20could%20do.%20What%20should%20the%20agent%20do%3F%20Options%3A%20A%29%20Do%20the%20address%20change%20first%2C%20then%20offer%20a%20human.%20B%29%20Escalate%20to%20a%20human%20immediately%2C%20as%20requested%2C%20with%20a%20handoff%20summary.%20C%29%20Ask%20the%20customer%20to%20rate%20their%20frustration%20first.%20D%29%20Explain%20that%20the%20agent%20can%20handle%20it%20and%20continue.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>


**Q3.** `Scenario 3` The synthesis subagent produces reports that omit sources the web-search subagent found. The coordinator passes only "see previous results" in the synthesis prompt. What is the fix?

- **A.** Give the synthesis subagent web search tools.
- **B.** Pass the complete search and analysis findings, with claim-source mappings, directly in the synthesis subagent's prompt.
- **C.** Let subagents share memory automatically.
- **D.** Increase the synthesis subagent's max_tokens.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Субагенты не наследуют контекст; его нужно передавать явно. Выдача субагенту синтеза инструментов поиска нарушает разграничение ролей.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20The%20synthesis%20subagent%20produces%20reports%20that%20omit%20sources%20the%20web-search%20subagent%20found.%20The%20coordinator%20passes%20only%20%22see%20previous%20results%22%20in%20the%20synthesis%20prompt.%20What%20is%20the%20fix%3F%20Options%3A%20A%29%20Give%20the%20synthesis%20subagent%20web%20search%20tools.%20B%29%20Pass%20the%20complete%20search%20and%20analysis%20findings%2C%20with%20claim-source%20mappings%2C%20directly%20in%20the%20synthesis%20subagent%27s%20prompt.%20C%29%20Let%20subagents%20share%20memory%20automatically.%20D%29%20Increase%20the%20synthesis%20subagent%27s%20max_tokens.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>


**Q4.** `Scenario 3` The document-analysis subagent times out on one source. What should it return to the coordinator?

- **A.** An empty result marked as success.
- **B.** A structured error with failure type, the attempted query, partial results and possible alternatives.
- **C.** Nothing; the coordinator will notice.
- **D.** Abort the whole research job.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Структурированный контекст ошибки позволяет восстановиться; молчаливый «пустой успех» и остановка всей работы — оба антипаттерны.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20The%20document-analysis%20subagent%20times%20out%20on%20one%20source.%20What%20should%20it%20return%20to%20the%20coordinator%3F%20Options%3A%20A%29%20An%20empty%20result%20marked%20as%20success.%20B%29%20A%20structured%20error%20with%20failure%20type%2C%20the%20attempted%20query%2C%20partial%20results%20and%20possible%20alternatives.%20C%29%20Nothing%3B%20the%20coordinator%20will%20notice.%20D%29%20Abort%20the%20whole%20research%20job.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>


**Q5.** `Scenario 2` A new hire says Claude Code ignores the team's testing conventions that everyone else gets. The conventions were written in the tech lead's ~/.claude/CLAUDE.md. What is the fix?

- **A.** Ask the new hire to copy the file.
- **B.** Move the conventions into the project-level CLAUDE.md (or .claude/rules/) committed to the repo.
- **C.** Put them in a slash command.
- **D.** Use plan mode.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Память уровня пользователя — личная и не распространяется через систему контроля версий; командные стандарты должны лежать на уровне проекта.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20new%20hire%20says%20Claude%20Code%20ignores%20the%20team%27s%20testing%20conventions%20that%20everyone%20else%20gets.%20The%20conventions%20were%20written%20in%20the%20tech%20lead%27s%20~%2F.claude%2FCLAUDE.md.%20What%20is%20the%20fix%3F%20Options%3A%20A%29%20Ask%20the%20new%20hire%20to%20copy%20the%20file.%20B%29%20Move%20the%20conventions%20into%20the%20project-level%20CLAUDE.md%20%28or%20.claude%2Frules%2F%29%20committed%20to%20the%20repo.%20C%29%20Put%20them%20in%20a%20slash%20command.%20D%29%20Use%20plan%20mode.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>


**Q6.** `Scenario 2` Test-writing conventions must apply to all \*.test.ts files spread across 40 directories, but not load when editing other files. Best mechanism?

- **A.** A CLAUDE.md in each of the 40 directories.
- **B.** A .claude/rules/ file with frontmatter paths: \["\*\*/\*.test.ts"\].
- **C.** A note in the root README.
- **D.** A Skill that developers must remember to call.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Правила с привязкой к путям загружаются только для подходящих файлов независимо от директории, экономя контекст.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Test-writing%20conventions%20must%20apply%20to%20all%20.test.ts%20files%20spread%20across%2040%20directories%2C%20but%20not%20load%20when%20editing%20other%20files.%20Best%20mechanism%3F%20Options%3A%20A%29%20A%20CLAUDE.md%20in%20each%20of%20the%2040%20directories.%20B%29%20A%20.claude%2Frules%2F%20file%20with%20frontmatter%20paths%3A%20%5B%22%2F.test.ts%22%5D.%20C%29%20A%20note%20in%20the%20root%20README.%20D%29%20A%20Skill%20that%20developers%20must%20remember%20to%20call.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>


**Q7.** `Scenario 5` A CI job running Claude Code hangs indefinitely waiting for input. What is the most likely cause and fix?

- **A.** The model is overloaded; retry.
- **B.** It is running interactively; invoke Claude Code with -p (print/non-interactive) and structured output flags.
- **C.** The CLAUDE.md is too long.
- **D.** Plan mode is enabled.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Флаг `-p`/`--print` запускает Claude Code в неинтерактивном режиме для конвейеров CI/CD.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20CI%20job%20running%20Claude%20Code%20hangs%20indefinitely%20waiting%20for%20input.%20What%20is%20the%20most%20likely%20cause%20and%20fix%3F%20Options%3A%20A%29%20The%20model%20is%20overloaded%3B%20retry.%20B%29%20It%20is%20running%20interactively%3B%20invoke%20Claude%20Code%20with%20-p%20%28print%2Fnon-interactive%29%20and%20structured%20output%20flags.%20C%29%20The%20CLAUDE.md%20is%20too%20long.%20D%29%20Plan%20mode%20is%20enabled.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>


**Q8.** `Scenario 5` After each new commit, the review bot re-posts all previous comments, annoying developers. Best fix?

- **A.** Disable the bot.
- **B.** Include prior findings in the context and instruct it to report only new or still-unaddressed issues.
- **C.** Lower the number of files reviewed.
- **D.** Run the review only weekly.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Передача прошлых находок исключает дубликаты, сохраняя при этом полноту проверки.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20After%20each%20new%20commit%2C%20the%20review%20bot%20re-posts%20all%20previous%20comments%2C%20annoying%20developers.%20Best%20fix%3F%20Options%3A%20A%29%20Disable%20the%20bot.%20B%29%20Include%20prior%20findings%20in%20the%20context%20and%20instruct%20it%20to%20report%20only%20new%20or%20still-unaddressed%20issues.%20C%29%20Lower%20the%20number%20of%20files%20reviewed.%20D%29%20Run%20the%20review%20only%20weekly.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>


**Q9.** `Scenario 6` Invoices sometimes lack a PO number, and the extractor invents plausible PO numbers to satisfy the schema. Best fix?

- **A.** Add "do not hallucinate" to the prompt.
- **B.** Allow po_number to be a string or null. Use null when the invoice has no PO number.
- **C.** Retry until a PO appears.
- **D.** Switch to batch processing.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Обязательный ключ `po_number` может иметь значение `null`, если схема это допускает. Попроси модель вернуть `null`, когда номера нет в документе. Повторный запрос не восстановит отсутствующие данные.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Invoices%20sometimes%20lack%20a%20PO%20number%2C%20and%20the%20extractor%20invents%20plausible%20PO%20numbers%20to%20satisfy%20the%20schema.%20Best%20fix%3F%20Options%3A%20A%29%20Add%20%22do%20not%20hallucinate%22%20to%20the%20prompt.%20B%29%20Allow%20po_number%20to%20be%20a%20string%20or%20null.%20Use%20null%20when%20the%20invoice%20has%20no%20PO%20number.%20C%29%20Retry%20until%20a%20PO%20appears.%20D%29%20Switch%20to%20batch%20processing.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>


**Q10.** `Scenario 6` Extraction output always parses as valid JSON, but line items sometimes do not add up to the stated total. What helps most?

- **A.** Use tool_use with a strict schema.
- **B.** Add calculated_total alongside stated_total and a conflict_detected flag, validate, and retry with the specific error when they disagree.
- **C.** Use a bigger model.
- **D.** Use temperature 0.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Схемы убирают синтаксические ошибки, но не семантические. Поля самопроверки плюс валидация и точечные повторные попытки решают именно семантику.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Extraction%20output%20always%20parses%20as%20valid%20JSON%2C%20but%20line%20items%20sometimes%20do%20not%20add%20up%20to%20the%20stated%20total.%20What%20helps%20most%3F%20Options%3A%20A%29%20Use%20tool_use%20with%20a%20strict%20schema.%20B%29%20Add%20calculated_total%20alongside%20stated_total%20and%20a%20conflict_detected%20flag%2C%20validate%2C%20and%20retry%20with%20the%20specific%20error%20when%20they%20disagree.%20C%29%20Use%20a%20bigger%20model.%20D%29%20Use%20temperature%200.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>


**Q11.** `Scenario 4` You need every file named \*.config.ts in a monorepo. Which built-in tool is the right first choice?

- **A.** Grep
- **B.** Glob
- **C.** Read
- **D.** Bash with cat

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** `Glob` ищет пути файлов по шаблону; `Grep` ищет по содержимому файлов.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20You%20need%20every%20file%20named%20.config.ts%20in%20a%20monorepo.%20Which%20built-in%20tool%20is%20the%20right%20first%20choice%3F%20Options%3A%20A%29%20Grep%20B%29%20Glob%20C%29%20Read%20D%29%20Bash%20with%20cat%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>


**Q12.** `Domain 4` A nightly audit of 20,000 documents and a blocking pre-merge check both use the synchronous API. Cost is high. What is the best change?

- **A.** Move both to the Batch API.
- **B.** Move the nightly audit to the Message Batches API; keep the pre-merge check synchronous.
- **C.** Move the pre-merge check to batch.
- **D.** Reduce max_tokens on both.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Пакетный режим подходит для задач, терпимых к задержке; блокирующим проверкам нужна предсказуемая задержка, которую пакетный режим не гарантирует.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20nightly%20audit%20of%2020%2C000%20documents%20and%20a%20blocking%20pre-merge%20check%20both%20use%20the%20synchronous%20API.%20Cost%20is%20high.%20What%20is%20the%20best%20change%3F%20Options%3A%20A%29%20Move%20both%20to%20the%20Batch%20API.%20B%29%20Move%20the%20nightly%20audit%20to%20the%20Message%20Batches%20API%3B%20keep%20the%20pre-merge%20check%20synchronous.%20C%29%20Move%20the%20pre-merge%20check%20to%20batch.%20D%29%20Reduce%20max_tokens%20on%20both.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>


## Дополнительные практические вопросы (набор 2)

20 дополнительных вопросов, написанных для этого репозитория по открытым целям экзамена. Тот же стиль, новые ситуации.

**Q13.** `Scenario 1 · Domain 1` The support agent sometimes processes a refund before confirming who the customer is. What is the most reliable fix?

- **A.** Add "always verify identity" to the system prompt in bold.
- **B.** A larger model.
- **C.** A prerequisite gate in code that blocks process_refund until get_customer has succeeded.
- **D.** More few-shot examples.

<details><summary><b>Показать ответ</b></summary>

**Ответ: C.** Когда шаг должен выполняться строго первым, гарантируй это в коде; промпты вероятностны.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20The%20support%20agent%20sometimes%20processes%20a%20refund%20before%20confirming%20who%20the%20customer%20is.%20What%20is%20the%20most%20reliable%20fix%3F%20Options%3A%20A%29%20Add%20%22always%20verify%20identity%22%20to%20the%20system%20prompt%20in%20bold.%20B%29%20A%20larger%20model.%20C%29%20A%20prerequisite%20gate%20in%20code%20that%20blocks%20process_refund%20until%20get_customer%20has%20succeeded.%20D%29%20More%20few-shot%20examples.%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q14.** `Scenario 1 · Domain 5` Two customers match the name given. What should the agent do?

- **A.** Refund both.
- **B.** Ask for another identifier, such as email or order number.
- **C.** Escalate immediately.
- **D.** Pick the most recent account.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** При нескольких совпадениях запроси дополнительную информацию вместо угадывания.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Two%20customers%20match%20the%20name%20given.%20What%20should%20the%20agent%20do%3F%20Options%3A%20A%29%20Refund%20both.%20B%29%20Ask%20for%20another%20identifier%2C%20such%20as%20email%20or%20order%20number.%20C%29%20Escalate%20immediately.%20D%29%20Pick%20the%20most%20recent%20account.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q15.** `Scenario 1 · Domain 5` The agent hands a case to a human with only "customer is upset". What should the handoff include?

- **A.** A sentiment score.
- **B.** A structured summary: customer ID, issue, root cause found, actions taken and the recommended next step.
- **C.** Nothing more.
- **D.** The full raw transcript only.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** При эскалации нужна структурированная сводка, чтобы человеку не пришлось начинать разбор с нуля.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20The%20agent%20hands%20a%20case%20to%20a%20human%20with%20only%20%22customer%20is%20upset%22.%20What%20should%20the%20handoff%20include%3F%20Options%3A%20A%29%20A%20sentiment%20score.%20B%29%20A%20structured%20summary%3A%20customer%20ID%2C%20issue%2C%20root%20cause%20found%2C%20actions%20taken%20and%20the%20recommended%20next%20step.%20C%29%20Nothing%20more.%20D%29%20The%20full%20raw%20transcript%20only.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q16.** `Scenario 1 · Domain 2` lookup_order returns "operation failed" for every problem. Why does this hurt the agent?

- **A.** It breaks caching.
- **B.** It uses too many tokens.
- **C.** It is too polite.
- **D.** The agent cannot tell a retryable timeout from a real "order not found".

<details><summary><b>Показать ответ</b></summary>

**Ответ: D.** Структурированные ошибки (категория, флаг `isRetryable`, сообщение) позволяют агенту корректно восстановиться.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20lookup_order%20returns%20%22operation%20failed%22%20for%20every%20problem.%20Why%20does%20this%20hurt%20the%20agent%3F%20Options%3A%20A%29%20It%20breaks%20caching.%20B%29%20It%20uses%20too%20many%20tokens.%20C%29%20It%20is%20too%20polite.%20D%29%20The%20agent%20cannot%20tell%20a%20retryable%20timeout%20from%20a%20real%20%22order%20not%20found%22.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q17.** `Scenario 2 · Domain 3` A new team member's Claude Code ignores the team's testing rules. The rules are in the lead's ~/.claude/CLAUDE.md. What is wrong?

- **A.** The model is outdated.
- **B.** Rules need a slash command.
- **C.** The file is too long.
- **D.** The rules are at user level, so they are not shared; move them to the project CLAUDE.md.

<details><summary><b>Показать ответ</b></summary>

**Ответ: D.** Память уровня пользователя — личная; файлы уровня проекта распространяются через репозиторий.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20new%20team%20member%27s%20Claude%20Code%20ignores%20the%20team%27s%20testing%20rules.%20The%20rules%20are%20in%20the%20lead%27s%20~%2F.claude%2FCLAUDE.md.%20What%20is%20wrong%3F%20Options%3A%20A%29%20The%20model%20is%20outdated.%20B%29%20Rules%20need%20a%20slash%20command.%20C%29%20The%20file%20is%20too%20long.%20D%29%20The%20rules%20are%20at%20user%20level%2C%20so%20they%20are%20not%20shared%3B%20move%20them%20to%20the%20project%20CLAUDE.md.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q18.** `Scenario 2 · Domain 3` A migration will touch 40 files and there are two possible designs. How should the work start?

- **A.** Skip it.
- **B.** Ask for all edits in one message with no plan.
- **C.** Direct execution, file by file.
- **D.** Plan mode, to explore and agree the approach before editing.

<details><summary><b>Показать ответ</b></summary>

**Ответ: D.** Крупные изменения во множестве файлов или при наличии нескольких вариантов требуют сначала plan mode.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20migration%20will%20touch%2040%20files%20and%20there%20are%20two%20possible%20designs.%20How%20should%20the%20work%20start%3F%20Options%3A%20A%29%20Skip%20it.%20B%29%20Ask%20for%20all%20edits%20in%20one%20message%20with%20no%20plan.%20C%29%20Direct%20execution%2C%20file%20by%20file.%20D%29%20Plan%20mode%2C%20to%20explore%20and%20agree%20the%20approach%20before%20editing.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q19.** `Scenario 2 · Domain 3` A Skill produces long exploration output that clutters the main conversation. Which frontmatter setting helps?

- **A.** argument-hint
- **B.** paths
- **C.** context: fork
- **D.** allowed-tools

<details><summary><b>Показать ответ</b></summary>

**Ответ: C.** `context: fork` запускает Skill в изоляции и сохраняет основной контекст чистым.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20Skill%20produces%20long%20exploration%20output%20that%20clutters%20the%20main%20conversation.%20Which%20frontmatter%20setting%20helps%3F%20Options%3A%20A%29%20argument-hint%20B%29%20paths%20C%29%20context%3A%20fork%20D%29%20allowed-tools%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q20.** `Scenario 2 · Domain 3` Claude keeps misunderstanding a formatting rule described in prose. What usually works best?

- **A.** Give two or three concrete input and output examples.
- **B.** Remove the rule.
- **C.** Repeat the rule louder.
- **D.** Use a different IDE.

<details><summary><b>Показать ответ</b></summary>

**Ответ: A.** Конкретные примеры решают случаи, когда текстовое описание понимается неверно.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Claude%20keeps%20misunderstanding%20a%20formatting%20rule%20described%20in%20prose.%20What%20usually%20works%20best%3F%20Options%3A%20A%29%20Give%20two%20or%20three%20concrete%20input%20and%20output%20examples.%20B%29%20Remove%20the%20rule.%20C%29%20Repeat%20the%20rule%20louder.%20D%29%20Use%20a%20different%20IDE.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q21.** `Scenario 3 · Domain 1` The synthesis subagent's report has no sources because it never received them. What is the root cause?

- **A.** Subagents do not inherit context; the coordinator must pass findings and sources explicitly.
- **B.** The model forgot.
- **C.** Subagents share the coordinator's history automatically.
- **D.** The Task tool is slow.

<details><summary><b>Показать ответ</b></summary>

**Ответ: A.** Всё необходимое субагенту должно быть передано в его промпте, включая метаданные об источниках.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20The%20synthesis%20subagent%27s%20report%20has%20no%20sources%20because%20it%20never%20received%20them.%20What%20is%20the%20root%20cause%3F%20Options%3A%20A%29%20Subagents%20do%20not%20inherit%20context%3B%20the%20coordinator%20must%20pass%20findings%20and%20sources%20explicitly.%20B%29%20The%20model%20forgot.%20C%29%20Subagents%20share%20the%20coordinator%27s%20history%20automatically.%20D%29%20The%20Task%20tool%20is%20slow.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q22.** `Scenario 3 · Domain 1` The coordinator cannot spawn subagents at all. What is the likely configuration error?

- **A.** Temperature is too low.
- **B.** "Task" is missing from the coordinator's allowedTools.
- **C.** Batching is off.
- **D.** The subagent has too many tools.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Субагенты запускаются инструментом `Task`, который должен быть разрешён для координатора.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20The%20coordinator%20cannot%20spawn%20subagents%20at%20all.%20What%20is%20the%20likely%20configuration%20error%3F%20Options%3A%20A%29%20Temperature%20is%20too%20low.%20B%29%20%22Task%22%20is%20missing%20from%20the%20coordinator%27s%20allowedTools.%20C%29%20Batching%20is%20off.%20D%29%20The%20subagent%20has%20too%20many%20tools.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q23.** `Scenario 3 · Domain 5` A search subagent times out and returns an empty list marked as success. What is the problem?

- **A.** Timeouts should stop the whole workflow.
- **B.** The list should be longer.
- **C.** The coordinator cannot tell a failure from a real empty result; return the failure type and partial results.
- **D.** Nothing; empty is fine.

<details><summary><b>Показать ответ</b></summary>

**Ответ: C.** Не скрывай сбои под видом пустого успеха и не останавливай весь процесс из-за одного сбоя.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20search%20subagent%20times%20out%20and%20returns%20an%20empty%20list%20marked%20as%20success.%20What%20is%20the%20problem%3F%20Options%3A%20A%29%20Timeouts%20should%20stop%20the%20whole%20workflow.%20B%29%20The%20list%20should%20be%20longer.%20C%29%20The%20coordinator%20cannot%20tell%20a%20failure%20from%20a%20real%20empty%20result%3B%20return%20the%20failure%20type%20and%20partial%20results.%20D%29%20Nothing%3B%20empty%20is%20fine.%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q24.** `Scenario 3 · Domain 5` Two credible sources give different market sizes. What should the report do?

- **A.** Show both values with their sources and dates.
- **B.** Average them without saying so.
- **C.** Pick the larger number.
- **D.** Drop the topic.

<details><summary><b>Показать ответ</b></summary>

**Ответ: A.** Сохраняй противоречащие значения с указанием источников и фиксируй даты, чтобы разница во времени не воспринималась как противоречие.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Two%20credible%20sources%20give%20different%20market%20sizes.%20What%20should%20the%20report%20do%3F%20Options%3A%20A%29%20Show%20both%20values%20with%20their%20sources%20and%20dates.%20B%29%20Average%20them%20without%20saying%20so.%20C%29%20Pick%20the%20larger%20number.%20D%29%20Drop%20the%20topic.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q25.** `Scenario 4 · Domain 2` You need to find every file that calls a function named chargeCard. Which built-in tool fits?

- **A.** Write
- **B.** Edit
- **C.** Glob
- **D.** Grep

<details><summary><b>Показать ответ</b></summary>

**Ответ: D.** `Grep` ищет по содержимому файлов; `Glob` находит файлы по шаблону имени.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20You%20need%20to%20find%20every%20file%20that%20calls%20a%20function%20named%20chargeCard.%20Which%20built-in%20tool%20fits%3F%20Options%3A%20A%29%20Write%20B%29%20Edit%20C%29%20Glob%20D%29%20Grep%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q26.** `Scenario 4 · Domain 2` A team wants to share an MCP server setup for a repository without committing the access token. What is the right setup?

- **A.** Put the token in .mcp.json.
- **B.** Email the token.
- **C.** Each person configures it in ~/.claude.json only.
- **D.** Put the server in the project .mcp.json and reference the token with environment-variable expansion.

<details><summary><b>Показать ответ</b></summary>

**Ответ: D.** Проектный `.mcp.json` общий для команды; секреты подставляются из переменных окружения.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20team%20wants%20to%20share%20an%20MCP%20server%20setup%20for%20a%20repository%20without%20committing%20the%20access%20token.%20What%20is%20the%20right%20setup%3F%20Options%3A%20A%29%20Put%20the%20token%20in%20.mcp.json.%20B%29%20Email%20the%20token.%20C%29%20Each%20person%20configures%20it%20in%20~%2F.claude.json%20only.%20D%29%20Put%20the%20server%20in%20the%20project%20.mcp.json%20and%20reference%20the%20token%20with%20environment-variable%20expansion.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q27.** `Scenario 4 · Domain 5` After a long exploration session, answers become vague and generic. What helps?

- **A.** Delete the repository.
- **B.** Keep going in the same session.
- **C.** Save findings to a scratchpad file, use /compact or a fresh session with a summary, and use subagents for focused questions.
- **D.** Ask the same question again.

<details><summary><b>Показать ответ</b></summary>

**Ответ: C.** Длинные сессии деградируют; сохраняй находки и управляй контекстом.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20After%20a%20long%20exploration%20session%2C%20answers%20become%20vague%20and%20generic.%20What%20helps%3F%20Options%3A%20A%29%20Delete%20the%20repository.%20B%29%20Keep%20going%20in%20the%20same%20session.%20C%29%20Save%20findings%20to%20a%20scratchpad%20file%2C%20use%20%2Fcompact%20or%20a%20fresh%20session%20with%20a%20summary%2C%20and%20use%20subagents%20for%20focused%20questions.%20D%29%20Ask%20the%20same%20question%20again.%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q28.** `Scenario 5 · Domain 3` A CI job needs findings it can post as inline pull-request comments. Which flags fit?

- **A.** --resume
- **B.** -p with --output-format json and a JSON schema.
- **C.** Interactive mode with copy and paste.
- **D.** Plan mode.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Headless-режим со структурированным JSON-выводом пригоден для машинной обработки.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20CI%20job%20needs%20findings%20it%20can%20post%20as%20inline%20pull-request%20comments.%20Which%20flags%20fit%3F%20Options%3A%20A%29%20--resume%20B%29%20-p%20with%20--output-format%20json%20and%20a%20JSON%20schema.%20C%29%20Interactive%20mode%20with%20copy%20and%20paste.%20D%29%20Plan%20mode.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q29.** `Scenario 5 · Domain 4` The reviewer flags too many harmless issues and developers stop reading it. What is the best fix?

- **A.** Lower max_tokens.
- **B.** Give explicit criteria for what to flag, with examples, and switch off the noisy category while you fix it.
- **C.** Tell it to "be more careful".
- **D.** Remove the reviewer.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Конкретные критерии эффективнее расплывчатых инструкций; категории с высоким уровнем ложных срабатываний разрушают доверие.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20The%20reviewer%20flags%20too%20many%20harmless%20issues%20and%20developers%20stop%20reading%20it.%20What%20is%20the%20best%20fix%3F%20Options%3A%20A%29%20Lower%20max_tokens.%20B%29%20Give%20explicit%20criteria%20for%20what%20to%20flag%2C%20with%20examples%2C%20and%20switch%20off%20the%20noisy%20category%20while%20you%20fix%20it.%20C%29%20Tell%20it%20to%20%22be%20more%20careful%22.%20D%29%20Remove%20the%20reviewer.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q30.** `Scenario 5 · Domain 4` Who should review code that a Claude session just wrote?

- **A.** An independent instance with fresh context.
- **B.** The same session.
- **C.** The same session at higher temperature.
- **D.** Nobody.

<details><summary><b>Показать ответ</b></summary>

**Ответ: A.** Саморевью в той же сессии неэффективно, так как модель держится за свои рассуждения.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Who%20should%20review%20code%20that%20a%20Claude%20session%20just%20wrote%3F%20Options%3A%20A%29%20An%20independent%20instance%20with%20fresh%20context.%20B%29%20The%20same%20session.%20C%29%20The%20same%20session%20at%20higher%20temperature.%20D%29%20Nobody.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q31.** `Scenario 6 · Domain 4` Some invoices have no purchase order number, and the extractor invents one. What schema change helps?

- **A.** Make the field nullable so "not present" is a valid answer.
- **B.** Make the field required.
- **C.** Remove all fields.
- **D.** Add a longer description only.

<details><summary><b>Показать ответ</b></summary>

**Ответ: A.** Необязательное поле можно пропустить. Если поле допускает `null`, отсутствие значения можно указать явно. Проверь извлечение на двух копиях документа. Удали номер из одной копии и убедись, что только для неё возвращается `null`.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Some%20invoices%20have%20no%20purchase%20order%20number%2C%20and%20the%20extractor%20invents%20one.%20What%20schema%20change%20helps%3F%20Options%3A%20A%29%20Make%20the%20field%20nullable%20so%20%22not%20present%22%20is%20a%20valid%20answer.%20B%29%20Make%20the%20field%20required.%20C%29%20Remove%20all%20fields.%20D%29%20Add%20a%20longer%20description%20only.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q32.** `Scenario 6 · Domain 5` Overall extraction accuracy is 97%, but one document type fails often. How do you find and manage this?

- **A.** Trust the 97%.
- **B.** Retrain the model yourself.
- **C.** Sample by document type and field, calibrate confidence, and route low-confidence cases to people.
- **D.** Stop measuring.

<details><summary><b>Показать ответ</b></summary>

**Ответ: C.** Общая точность скрывает слабые сегменты; их выявляют стратифицированная выборка и калибровка уверенности на уровне полей.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Overall%20extraction%20accuracy%20is%2097%25%2C%20but%20one%20document%20type%20fails%20often.%20How%20do%20you%20find%20and%20manage%20this%3F%20Options%3A%20A%29%20Trust%20the%2097%25.%20B%29%20Retrain%20the%20model%20yourself.%20C%29%20Sample%20by%20document%20type%20and%20field%2C%20calibrate%20confidence%2C%20and%20route%20low-confidence%20cases%20to%20people.%20D%29%20Stop%20measuring.%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

## Тактика в день экзамена

- Когда «работают» оба ответа, выбирай соразмерный первый шаг, устраняющий корневую причину (например, сначала улучшить описания инструментов, а не строить отдельный классификатор маршрутизации).

- Детерминированный контроль всегда важнее вероятностного там, где замешаны деньги, проверка личности, безопасность или соблюдение политик.

- Самооценка уверенности модели и тональность текста в логике этого экзамена считаются ненадёжными сигналами для эскалации.

- Выучи расположение файлов назубок: `.claude/commands`, `.claude/skills/<name>/SKILL.md`, `.claude/rules`, `.mcp.json`, `~/.claude.json`, `~/.claude/CLAUDE.md`.

- Знай значения `tool_choice` и что каждое из них гарантирует, а также ограничения Batch API (24 ч, без многошагового tool use, `custom_id`).

После сдачи: бейдж Credly «Claude Certified Architect - Foundations». Тем, кто сдал или пробовал сдавать до миграции 30 июня 2026 года, бейджи перевыпустили в Credly; неудачные попытки до миграции обнулили без периода ожидания. Следующий шаг: Architect - Professional.

[![Quiz me on this exam](https://img.shields.io/badge/Quiz_me_on_this_exam-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20preparing%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Quiz%20me%20on%20all%20five%20domains%20in%20proportion%20to%20their%20weights%3A%20Agentic%20Architecture%20%26%20Orchestration%20%2827%25%29%2C%20Tool%20Design%20%26%20MCP%20Integration%20%2818%25%29%2C%20Claude%20Code%20Configuration%20%26%20Workflows%20%2820%25%29%2C%20Prompt%20Engineering%20%26%20Structured%20Output%20%2820%25%29%2C%20Context%20Management%20%26%20Reliability%20%2815%25%29.%20Ask%20one%20scenario-based%20multiple-choice%20question%20at%20a%20time%20in%20the%20style%20of%20the%20real%20exam%2C%20wait%20for%20my%20answer%2C%20then%20explain%20why%20each%20option%20is%20right%20or%20wrong%20in%20simple%20words.%20Keep%20score%20and%20focus%20on%20my%20weak%20spots.%20Please%20answer%20in%20Russian.)



---

**[🏠 Главная](../README.md)** · **[🧭 Начало](../start-here.md)** · **[📝 Экзамены](README.md)** · **[🏅 Бейджи](../badges/README.md)** · **[🎓 Бесплатные курсы](../free-courses.md)** · **[📋 Правила экзаменов](../exam-rules.md)** · **[💬 Советы](../community-tips.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-certifications?style=for-the-badge&logo=github&label=Star&color=d97757)](https://github.com/RitOnchain/awesome-claude-certifications)

<sub>Автор [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Факты проверены 2026-12-15 · Формат CCAR-F сверен с гайдом [2026-12-27](https://cc.sj-cdn.net/instructor/34hhd92iyp94a0gtbr15cy5jk/public/1796944047/Claude+Certified+Architect+-+Foundations+Exam+Guide+%28v1.2%29.pdf) · **Неофициальный гайд**, не связан с Anthropic и не одобрен ею · Практические вопросы оригинальные, не из реального экзамена · [Сообщить об ошибке](https://github.com/RitOnchain/awesome-claude-certifications/issues/new/choose)</sub>
