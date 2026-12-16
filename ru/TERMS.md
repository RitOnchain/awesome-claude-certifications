# Глоссарий перевода (`ru/TERMS.md`)

Этот глоссарий задаёт единую терминологию для русского перевода `awesome-claude-certifications`.

> **Правило оформления:** обратные кавычки используем только для кода — параметров, полей, значений, команд, флагов, путей, имён инструментов (`tool_choice`, `stop_reason`, `.mcp.json`, `Grep`). Термины и названия пишем обычным текстом: tool use, few-shot, MCP, MCP-ресурс, Claude Code, Claude Certified Architect - Foundations (CCAR-F), OnVUE, Global Premier. Если в оригинале название оформлено как код, сохраняем это оформление.
>
> **Правило первого упоминания:** пояснение или английский вариант в скобках даём один раз на файл (например: «tool use (вызов инструментов моделью)», «хук (hook): код, который гарантированно срабатывает на событие агента»). Если термин впервые встречается в заголовке, кнопке, ячейке таблицы или английском тексте вопроса, даём пояснение в ближайшем обычном абзаце.

## 1. Экзамены, программы и платформы

| Термин | Как пишем в переводе | Пояснение |
|---|---|---|
| Claude Certified Associate - Foundations (CCAO-F) | Claude Certified Associate - Foundations (CCAO-F) | Базовый экзамен для нетехнических специалистов; оставляем на английском |
| Claude Certified Developer - Foundations (CCDV-F) | Claude Certified Developer - Foundations (CCDV-F) | Базовый экзамен для разработчиков; оставляем на английском |
| Claude Certified Developer - Professional (CCDV-P) | Claude Certified Developer - Professional (CCDV-P) | Профессиональный экзамен для разработчиков; оставляем на английском |
| Claude Certified Architect - Foundations (CCAR-F) | Claude Certified Architect - Foundations (CCAR-F) | Базовый экзамен для архитекторов; оставляем на английском |
| Claude Certified Architect - Professional (CCAR-P) | Claude Certified Architect - Professional (CCAR-P) | Профессиональный экзамен для архитекторов; оставляем на английском |
| Названия доменов (Agentic Architecture & Orchestration, Tool Design & MCP Integration, Claude Code Configuration & Workflows, Prompt Engineering & Structured Output, Context Management & Reliability) | Оставляем на английском | Русское пояснение даём один раз — в таблице Blueprint. В заголовках оставляем только английское название |
| Названия бейджей (Claude Partner Badge: Claude Code, Claude Frontier Deployed Resident, Claude Frontier Deployed Engineer, Claude Enterprise Champion, Claude Enterprise Ambassador) | Оставляем на английском | Официальные названия бейджей на Credly. Короткая форма Partner Badge: Claude Code допустима там, где так в оригинале |
| Программы и площадки (Claude Partner Network, Anthropic Partner Academy, Claude Academy, Claude Frontier Academy, Claude Campus program, Claude Community Ambassadors) | Оставляем на английском | Официальные названия программ и учебных платформ Anthropic. Короткая форма Partner Academy допустима там, где так в оригинале |
| Названия курсов (Claude 101, Claude Platform 101, Building with the Claude API, Claude Code 101, Claude Code in Action, Introduction to Model Context Protocol, AI Fluency: Framework & Foundations, AI capabilities and limitations, Introduction to Claude Cowork, Introduction to evals, Deploying Claude Enterprise with confidence, Claude with Amazon Bedrock, Claude on Google Cloud, Introduction to agent skills, Introduction to subagents) | Оставляем на английском в едином написании | В оригинале написание местами расходится («in Action» / «in action», «Framework & Foundations» / «Framework and foundations»); используем единый вариант из словаря, ссылки не меняем |
| Платформы (Pearson, OnVUE, Credly) | Pearson, OnVUE, Credly | Названия экзаменационного провайдера, системы онлайн-прокторинга и платформы бейджей |
| Уровни партнёрства (Registered, Certified, Select, Preferred, Global Premier) | Оставляем на английском | Официальные статусы в Claude Partner Network |

## 2. Технические термины, код и инструменты

| Термин | Как пишем в переводе | Пояснение |
|---|---|---|
| tool use | tool use | При первом упоминании: tool use (вызов инструментов моделью) |
| `tool_use` | `tool_use` | Тип блока в ответе API и значение `stop_reason` (параметр API называется `tool_choice`) |
| `tool_choice` (`auto`, `any`, forced) | `tool_choice` | Параметр выбора инструмента в API (`auto`, `any`, принудительный вызов) |
| hook (`PostToolUse`, pre-call interception) | хук (hook) / хук | При первом упоминании «хук (hook)», далее «хук». Пояснение: код, который гарантированно срабатывает на событие агента, например до или после вызова инструмента |
| few-shot / few-shot prompting | few-shot | При первом упоминании: few-shot (примеры прямо в промпте) |
| prompt caching | prompt caching | При первом упоминании: prompt caching (кэширование промптов) |
| MCP (Model Context Protocol) | MCP | При первом упоминании: MCP (протокол подключения внешних инструментов и данных) |
| MCP resource | MCP-ресурс / ресурс MCP | Ресурсы MCP, отдающие каталоги схем, документации и т. п. |
| Agent SDK, Claude Code, Message Batches API / Batch API, JSON Schema, Pydantic | Оставляем на английском | Названия SDK, продуктов, API и библиотек |
| structured output | структурированный вывод (structured output) | Гарантированный формат ответа (обычно JSON по схеме) |
| `stop_reason` (`tool_use`, `end_turn`), `max_tokens`, `custom_id`, `isError`, `errorCategory`, `isRetryable`, `allowedTools`, `AgentDefinition` | Оставляем в коде (`...`) | Имена полей, параметров и типов в API / SDK |
| agentic loop | агентный цикл | Цикл «запрос → проверка `stop_reason` → вызов инструмента → `tool_result`» |
| coordinator | координатор | Главный агент, распределяющий задачи между субагентами |
| subagent | субагент | Подчинённый агент; встроенный исследовательский субагент — субагент `Explore` |
| Конфиги, пути и флаги (`CLAUDE.md`, `.claude/rules/`, `.claude/commands/`, `.claude/skills/<name>/SKILL.md`, `.mcp.json`, `~/.claude.json`, `-p` / `--print`, `--output-format json`, `--json-schema`, `--resume`, `fork_session`, `/memory`, `/compact`, `context: fork`, `allowed-tools`, `argument-hint`) | Оставляем на английском в коде | Пути к файлам, команды и CLI-флаги |
| frontmatter | frontmatter | При первом упоминании: frontmatter (YAML-шапка файла) |
| path glob | glob-шаблон пути | Маска путей файлов (например, `**/*.test.ts`) |
| slash command | слэш-команда | Пользовательская команда вида `/...` в Claude Code |
| Skill (в Claude Code) | Skill | При первом упоминании: Skill (набор инструкций, который Claude подгружает по необходимости) |
| plan mode / direct execution | plan mode (режим планирования) / прямое выполнение | Режим предварительного планирования vs немедленное внесение правок |
| headless | headless-режим | Неинтерактивный запуск без UI (например, в CI/CD через `-p`) |
| built-in tools (`Grep`, `Glob`, `Read`, `Write`, `Edit`, `Bash`, `Task`) | встроенные инструменты | Названия самих инструментов оставляем на английском в коде; для `Task` при первом упоминании даём пояснение «инструмент для запуска субагентов» |
| evals | evals | При первом упоминании: evals (проверка качества ответов модели на наборе тестов) |
| prerequisite gate | программная проверка предусловий (prerequisite gate) | Кодовая проверка, блокирующая действие до выполнения обязательного шага |
| handoff | передача (handoff) | Что именно передаётся (диалог, обращение, контекст), уточняем по контексту. Слово «кейс» не используем |
| escalation | эскалация | Перевод обращения на оператора-человека |
| deterministic / probabilistic | детерминированный / вероятностный | Строго гарантированный кодом vs зависящий от генерации модели |
| provenance | привязка к источнику (provenance) | Сохранение связи между утверждением и его первоисточником |
| confidence calibration | калибровка уверенности (confidence calibration) | Настройка оценок уверенности модели на размеченных данных |
| stratified random sampling | стратифицированная случайная выборка | Случайная выборка с разбивкой по категориям (типам документов, полям) |
| scratchpad file | файл-черновик (scratchpad) | Промежуточный файл для фиксации находок в длинной сессии |
| system prompt | системный промпт | Системная инструкция для модели |
| prompt chaining | цепочка промптов (prompt chaining) | Последовательный вызов промптов по шагам |
| task decomposition | декомпозиция задачи | Разбиение сложной задачи на подзадачи |
| orchestration | оркестрация | Управление работой нескольких агентов или шагов |
| hub-and-spoke | схема «координатор и субагенты» (hub-and-spoke) | Архитектура, где всё взаимодействие идёт через центрального координатора |
| least privilege | принцип минимальных прав (least privilege) | Выдача агенту или субагенту только тех прав и инструментов, что нужны для роли |
| lost in the middle | эффект lost in the middle | Эффект: модель хуже учитывает середину длинного контекста |
| error propagation | передача информации об ошибках (error propagation) | Проброс структурированных сведений об ошибке на уровень координатора |
| retry | повторная попытка; в контексте API можно «ретрай» | Повтор вызова при ошибке |
| human review | проверка человеком | Маршрутизация сложных или сомнительных результатов на человека |
| false positive | ложное срабатывание | Ошибочное замечание или срабатывание проверки |
| nullable | nullable | Поле, которое может быть `null` |
| latency | задержка | Время ожидания ответа от API |
| harness | обвязка (harness) | Программный каркас вокруг модели (цикл, инструменты, хуки, сессии) |
| cache breakpoint | точка кэширования (cache breakpoint) | Маркер границы стабильного префикса для prompt caching |
| accept edits | режим accept edits | Режим Claude Code, в котором правки файлов принимаются автоматически |
| progressive summarization | последовательное сжатие истории (progressive summarization) | Поэтапное сжатие истории диалога по мере её роста |
| case facts | блок «case facts» (ключевые факты обращения) | Постоянный блок с ключевыми фактами, который не теряется при сжатии |
| Ask Claude | кнопка **Ask Claude** | Подпись кнопки и бейдж оставляем узнаваемыми; в URL `q=` добавляем `%20Please%20answer%20in%20Russian.` |

## 3. Экзаменационные и организационные термины

| Термин | Как пишем в переводе | Пояснение |
|---|---|---|
| proctored exam / proctored certification | экзамен с прокторингом / сертификация с прокторингом | Экзамен под наблюдением проктора (онлайн через OnVUE или очно) |
| test centre | экзаменационный центр | Очный центр тестирования Pearson |
| closed book | без вспомогательных материалов (closed book) | Запрещены заметки, документация, переводчики и ИИ |
| scenario-based multiple choice | сценарные вопросы с выбором ответа | Вопросы по описанному сценарию; в каждом вопросе указано, сколько ответов выбрать |
| multiple response | вопросы с несколькими правильными ответами | Вопросы, где нужно выбрать несколько вариантов |
| item / unscored item | вопрос (задание) / неоцениваемый вопрос | Включая пилотные вопросы, не влияющие на балл |
| pass mark / scaled score | проходной балл / шкалированный балл | Проходной балл 720 по шкале 100–1 000 |
| criterion-referenced | критериальная оценка | Оценка по фиксированному стандарту, а не относительно других сдающих |
| blueprint | структура экзамена (blueprint) | Распределение доменов и их весов на экзамене |
| domain | домен | Тематический раздел экзамена |
| task statement | проверяемый навык (task statement) | Конкретный пункт программы внутри домена |
| minimally qualified candidate | минимально квалифицированный кандидат | Официальный профиль кандидата, который должен уверенно сдать экзамен |
| distractor | дистрактор | Неверный вариант ответа в тесте |
| partner tier | уровень партнёрства | Статус компании в Claude Partner Network |
| voucher | ваучер | Предоплаченный код на одну попытку сдачи |
| accommodations | особые условия сдачи | Спецусловия через Pearson (например, дополнительное время) |
| ESL extra time | дополнительное время для неносителей английского (ESL) | Продление времени экзамена для тех, у кого английский не родной |
| completion badge | бейдж о прохождении курса | Бейдж бесплатных курсов Claude Academy (без срока действия) |
| capstone | итоговый практический проект (capstone) | Финальное практическое задание в программе партнёрского бейджа |
| in scope / out of scope | входит в экзамен / не входит в экзамен | Темы, которые проверяются или не проверяются на конкретном экзамене |
| retake | пересдача | Повторная попытка сдачи экзамена |
| assessment | тест | Например, бесплатный тест для продления (renewal assessment) |
| seat time | общее время в системе экзамена (seat time) | Полное время сеанса с учётом проверки и опроса |
| Show answer | Показать ответ | Заголовок блока `<details>` в практических вопросах |
| Unofficial guide | Неофициальный гайд | Обязательная пометка о том, что гайд не связан с Anthropic |
