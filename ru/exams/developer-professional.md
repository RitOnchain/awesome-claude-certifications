<sub>Неофициальный русский перевод гайда [@RitOnchain](https://x.com/RitOnchain) из репозитория [awesome-claude-certifications](https://github.com/RitOnchain/awesome-claude-certifications) (коммит `e4dae76`, дата перевода: 2026-12-15). Текст распространяется по лицензии [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Гайд не связан с Anthropic и не одобрен ею.</sub>

**[🏠 Главная](../README.md)** · **[🧭 С чего начать](../start-here.md)** · **[📝 Экзамены](README.md)** · **[🏅 Бейджи](../badges/README.md)** · **[🎓 Бесплатные курсы](../free-courses.md)** · **[📋 Правила экзамена](../exam-rules.md)** · **[💬 Советы](../community-tips.md)**

# Claude Certified Developer - Professional (CCDV-P)

> Для старших инженеров и SRE, которые запускают Claude в продакшене.

[![Be my tutor](https://img.shields.io/badge/Be_my_tutor-d97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Be%20my%20tutor%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20First%20ask%20me%205%20quick%20questions%20to%20find%20my%20level.%20Then%20teach%20me%20one%20exam%20domain%20at%20a%20time%20in%20simple%20words%20with%20real%20work%20examples%2C%20and%20quiz%20me%20after%20each%20one.%20Do%20not%20use%20real%20exam%20questions%3B%20write%20your%20own%20in%20the%20same%20style.%20Please%20answer%20in%20Russian.) [![Build my study plan](https://img.shields.io/badge/Build_my_study_plan-d97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Build%20me%20a%20week-by-week%20study%20plan%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Ask%20me%20my%20background%2C%20how%20many%20hours%20per%20week%20I%20have%20and%20my%20exam%20date%20first.%20Then%20give%20a%20plan%20with%20free%20Claude%20Academy%20courses%2C%20hands-on%20practice%20tasks%20and%20a%20checkpoint%20for%20each%20week.%20Please%20answer%20in%20Russian.) [![Give me a mock test](https://img.shields.io/badge/Give_me_a_mock_test-d97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Give%20me%20a%20timed%20mock%20test%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam%3A%2010%20scenario-based%20multiple-choice%20questions%20weighted%20by%20the%20official%20exam%20domains%2C%20one%20at%20a%20time.%20Do%20not%20reveal%20answers%20until%20I%20finish%2C%20then%20score%20me%20by%20domain%20and%20tell%20me%20what%20to%20study%20next.%20Write%20original%20questions%20only.%20Please%20answer%20in%20Russian.)

| <img src="../../assets/img/image3.png" width="255"> | <img src="../../assets/img/image18.png" width="255"> |
|---|---|
| Бейдж Credly | Иллюстрация учебного трека |

<sub>Официальные материалы для сертификации Developer - Professional (самой новой из пяти; руководство v1.0 действует с ноября 2026 года).</sub>

## Коротко об экзамене

| **Код экзамена** | CCDV-P |
|---|---|
| **Уровень** | Professional (Credly: Intermediate) |
| **Вопросы** | 70 (60 оцениваемых, 10 неоцениваемых) |
| **Формат вопросов** | Сценарные вопросы с выбором одного или нескольких вариантов ответа |
| **Время** | 120 минут |
| **Проходной балл** | 720 / 1 000 |
| **Стоимость** | \$175 USD |
| **Требования** | Нет. Рекомендуется Developer - Foundations (знание его программы подразумевается). |
| **Срок действия** | 12 месяцев |
| **Уровень партнёра** | Засчитывается при получении партнёрского уровня |
| **Руководство к экзамену** | [v1.0, действует с ноября 2026 (PDF)](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794947325/Claude_Certified_Developer-Professional_Exam_Guide.pdf) |
| **Бесплатная подготовка** | [Developer - Professional Prep Courses](https://anthropic-partners.skilljar.com/path/claude-certified-developer-professional) (8 курсов по доменам) |
| **Дата запуска** | Anthropic не публиковал. Руководство датировано ноябрём 2026 года; на странице Pearson экзамен появился после обновления 24 ноября 2026 года; кандидаты сообщали о записи на ноябрь 2026 года (сторонний источник). |

## Для кого этот экзамен

Для инженеров, которые **эксплуатируют** системы на базе Claude в продакшене и отвечают за аптайм и показатели качества SLO, разбор инцидентов, расходы по приложениям и клиентам (тенантам), защиту от атак и всё чаще — за парки агентов-разработчиков: старших и ведущих инженеров, платформенных инженеров, SRE и solutions-инженеров. По руководству от тебя ожидается, что ты уже вывел в продакшен хотя бы одного агента с tool use (вызовом инструментов моделью), а не просто чат-бота, ежедневно работаешь с Messages API, Agent SDK, Claude Managed Agents, Claude Code и MCP (открытым протоколом подключения внешних инструментов и данных), а также знаешь стеки наблюдаемости, проверки evals (проверка качества ответов модели на наборе тестов) в CI/CD и квоты с изоляцией для мультитенантных систем.

## Структура экзамена (Blueprint)

| **\#** | **Домен** | **Вес** | **Примерно вопросов** |
|---|---|---|---|
| 1 | Advanced Agent Architecture and Orchestration (Продвинутая архитектура и оркестрация агентов) | 17% | 10 |
| 2 | Production Integration, Reliability, and Knowledge Grounding (Продакшен-интеграция, надёжность и опора на знания) | 20% | 12 |
| 3 | Observability and Production Monitoring (Наблюдаемость и продакшен-мониторинг) | 12% | 7 |
| 4 | Advanced Debugging and Incident Response (Продвинутая отладка и реагирование на инциденты) | 10% | 6 |
| 5 | Evaluation Engineering and Quality Assurance (Инженерия оценок качества и QA) | 12% | 7 |
| 6 | Cost and Latency Optimization at Scale (Оптимизация стоимости и задержки на масштабе) | 8% | 5 |
| 7 | Runtime Guardrails and Production Security (Защитные барьеры в рантайме и безопасность продакшена) | 11% | 7 |
| 8 | Agent Fleet Operations for Software Delivery (Управление парком агентов для разработки ПО) | 10% | 6 |

## Конспект по доменам

### 1. Advanced Agent Architecture and Orchestration (17%)

- Иерархии координатор/воркеры, параллельный запуск субагентов, границы делегирования и изоляции контекста, межагентное взаимодействие, цепочки согласования.

- Надёжное выполнение (durable execution): сохранение сессий, контрольные точки (checkpoints), возобновляемость, архитектура памяти, которая переживает перезапуски и обновления моделей.

- Эволюция архитектуры на основе данных из продакшена (переход от жёсткого рабочего процесса к агенту и обратно), выбор стандартов обвязки (harness) и фреймворков.

- Политика работы с контекстом на пределе окна: сжатие и редактирование контекста, постоянная память, безопасное для кэша изменение инструкций в середине диалога, вынос больших каталогов инструментов за пределы контекста (поиск инструментов / постепенное раскрытие).

### 2. Production Integration, Reliability, and Knowledge Grounding (20%)

- Повторные попытки (ретраи) с экспоненциальной задержкой, предохранители (circuit breakers), плавная деградация, резервный переход (fallback) между моделями, регионами и платформами с различением лимитов запросов, отказов по безопасности и остановок из-за переполнения контекстного окна, а также с учётом паритета возможностей на разных платформах.

- Стратегия работы с лимитами, очереди и обратное давление (backpressure), пакетные пайплайны, мультитенантные квоты и изоляция, планирование ёмкости; определение узкого места.

- MCP в продакшене: удалённое развёртывание и аутентификация, версионирование инструментов и схем, тестирование миграций моделей на поломки поведения, маршрутизация через шлюз, версионирование промптов, поэтапная раскатка и откат.

- Поиск на масштабе: агентный поиск против RAG (поиска с дополнением генерации), разбиение на чанки, эмбеддинги, гибридный поиск, переранжирование (reranking), контекстуальный поиск (contextual retrieval); цитирование источников, сигналы неопределённости и уверенности; диагностика сбоев поиска по этапам.

### 3. Observability and Production Monitoring (12%)

- Распределённая трассировка циклов агента и вызовов инструментов (OpenTelemetry), метрики токенов и стоимости, диагностика кэша, структурированные логи, запись содержимого с учётом ограничений приватности вроде zero data retention (нулевого хранения данных).

- SLI/SLO, алерты и дашборды, деградация качества (drift) и регрессии после обновлений моделей, аномальное потребление.

- Анализ трассировок на масштабе: сэмплирование, агрегация, разбор когорт сбоев.

### 4. Advanced Debugging and Incident Response (10%)

- Локализация источника проблемы между ответом модели, обвязкой, инструментами и данными в многошаговых, мультиагентных и недетерминированных сбоях; отказы модели как отдельный класс сбоев; ошибки опоры на найденные данные.

- Сортировка инцидентов, смягчение последствий, откат, коммуникация; превращение инцидентов в регрессионные evals, мониторы и постмортемы.

### 5. Evaluation Engineering and QA (12%)

- Офлайн-системы оценки: эталонные наборы (golden sets), регрессионные наборы, поведенческие проверки, ворота в CI/CD, опора на источники и точность поиска, критерии релиза; защита от утечки тестовых данных в обучение (contamination), насыщения тестов (saturation) и пробелов в покрытии.

- Инженерия LLM-судей (LLM-as-judge): калибровка по разметке людей, критерии оценки, смещение из-за позиции или длины ответа, согласованность между оценщиками, дрейф судьи.

- Качество в продакшене: сэмплирование живого трафика, A/B-тесты, петли обратной связи, метрики, подобранные под конкретную задачу.

### 6. Cost and Latency Optimization at Scale (8%)

- Моделирование и прогнозирование затрат на парк агентов, маршрутизация и каскады моделей, стратегия кэширования и его диагностика, экономика пакетной обработки против реального времени, бюджеты на уровне тенантов.

- Задержка (latency): время до первого токена против общей задержки; стриминг, параллельные вызовы инструментов, точки кэширования (cache checkpointing), настройка уровня усилий (`effort`).

### 7. Runtime Guardrails and Production Security (11%)

- Многослойные защитные барьеры: фильтры входа и выхода, удаление персональных данных (PII), политики на базе хуков (hooks — кода, который гарантированно срабатывает на событие агента), предотвращение разрушительных действий, песочница (sandboxing), этапы подтверждения человеком, обработка отказов модели, настройка баланса ложных срабатываний и пропусков (FP/FN).

- Защита от угроз: инъекции в промпт, отравление инструментов и памяти, каналы утечки данных, опасная связка «приватные данные + недоверенный ввод + внешняя коммуникация»; red-teaming; безопасная конфигурация MCP; OWASP Top 10 for LLM Applications и NIST AI RMF (и его Generative AI Profile).

- Идентификация и секреты: идентификация агента, федерация идентификации рабочих нагрузок (workload identity federation) вместо статических ключей, инструменты по принципу минимальных прав (least privilege), журналы аудита.

### 8. Agent Fleet Operations for Software Delivery (10%)

- Параллельные агенты в изолированных `git worktree`, декомпозиция задачи, стратегия слияния и разрешения конфликтов, телеметрия парка агентов.

- ИИ-ревью кода сначала запускается в теневом режиме (shadow mode) и калибруется по проверке человеком, прежде чем блокировать слияния.

- Автономные агенты без участия человека: запуск по цели, расписанию или событию (например, первый реагирующий на падение CI) с контрольными точками, уведомлениями и эскалацией.

- Настройка на уровне организации: управляемые настройки (managed settings), белые списки MCP, телеметрия, маршрутизация через шлюз, регламенты совместного использования промптов, Skills (наборов инструкций, которые Claude подгружает по необходимости) и MCP-серверов.

## Официальная бесплатная подготовка: трек Developer - Professional

На странице подготовки перечислены восемь курсов по доменам и подобранный для каждого домена набор документации Anthropic, инженерных статей, блокнотов из Claude Cookbook и уроков. [Учебный трек](https://anthropic-partners.skilljar.com/path/claude-certified-developer-professional)

| **Подготовительный курс** | **Длительность** |
|---|---|
| Production Integration, Reliability, and Knowledge Grounding | 13 мин |
| Advanced Agent Architecture and Orchestration | 109 мин |
| Observability and Production Monitoring | 29 мин |
| Evaluation Engineering and Quality Assurance | 14 мин |
| Runtime Guardrails and Production Security | 79 мин |
| Advanced Debugging and Incident Response | 40 мин |
| Agent Fleet Operations for Software Delivery | 52 мин |
| Cost and Latency Optimization at Scale | (показано на странице; время не зафиксировано) |

Рекомендованные материалы со страницы подготовки (ищи эти названия на anthropic.com, claude.com/blog, в документации и Claude Cookbook):

- Надёжность: документация по Rate limits, API errors, Streaming messages; статья Contextual retrieval (Anthropic) и блокноты по RAG в Claude Cookbook; документация по Search results, Citations, Reduce hallucinations.

- Архитектура: «How we built our multi-agent research system»; документация по Multiagent orchestration; «Effective harnesses for long-running agents»; блокнот из Cookbook «Context engineering: memory, compaction, and tool clearing»; уроки и блог про Claude Managed Agents; «Equipping agents with Agent Skills».

- Наблюдаемость: OpenTelemetry tracing for the Claude API (документация + Cookbook); документация Monitoring Claude Code; наблюдаемость Agent SDK.

- Evals: «Demystifying evals for AI agents»; «Infrastructure noise in agentic coding evals»; оценка инструментов в Cookbook; «Writing effective tools for AI agents».

- Безопасность: документация «Securely deploying AI agents» и «Hosting the Agent SDK»; «How we contain Claude across products»; «Mitigate jailbreaks and prompt injections»; «CISO's guide to agentic AI»; уроки о хуках как точках согласования и режимах разрешений.

- Инциденты: «A postmortem of three recent issues»; «An update on Claude Code quality reports»; документация Troubleshooting tool use.

- Управление парком агентов: документация Run agents in parallel; блокнот из Cookbook «Orchestrate subagents at scale»; уроки по CI/CD, GitHub Actions и ревью кода, задачам по расписанию и в headless-режиме.

- Стоимость и задержка: документация по Prompt caching; «Lessons from building Claude Code: Prompt caching is everything»; документация по Batch processing; Cookbook по оптимизации стоимости; выбор модели и уровня `effort`.

## План с нуля до экзамена (10 недель для инженера, который уже сдал или может сдать CCDV-F)

- [ ] **Недели 1–2 · Архитектура + устойчивое состояние:** Долгоживущий агент с контрольными точками, возобновляемыми сессиями, политикой сжатия контекста и веерным запуском субагентов
- [ ] **Неделя 3 · Надёжность + масштаб:** Нагрузочное тестирование с экспоненциальной задержкой, предохранителем (circuit breaker), резервной моделью/регионом; квоты на тенанта и очередь с обратным давлением
- [ ] **Неделя 4 · Поиск:** Контекстуальный поиск + гибридный поиск + переранжирование; метрики поиска по этапам; цитирование
- [ ] **Неделя 5 · Наблюдаемость:** Трассировки OpenTelemetry для циклов агента и инструментов; дашборды токенов/стоимости; SLO и алерты; проверка дрейфа после смены модели
- [ ] **Неделя 6 · Evals:** Ворота evals в CI с эталонным набором; калиброванный LLM-судья; сэмплирование онлайн-трафика и план A/B-теста
- [ ] **Неделя 7 · Безопасность:** Модель угроз для агента с tool use (OWASP LLM Top 10); тестовые атаки на инъекции и отравление; идентификация рабочих нагрузок; журналы аудита
- [ ] **Неделя 8 · Управление парком:** Параллельные агенты-разработчики в изолированных worktree; ИИ-ревью кода в теневом режиме; агент по расписанию без участия человека с эскалацией; управляемые настройки + белый список MCP
- [ ] **Неделя 9 · Инциденты + стоимость:** Написать постмортем по учебной аварии и превратить его в evals и мониторы; модель стоимости для маршрутизации и каскада моделей
- [ ] **Неделя 10 · Практика + повторение:** Примеры из руководства, тренировочный набор ниже, перечитать каждый навык из программы; записаться и пройти проверку системы

## Тренировочные вопросы (написаны специально для этого гайда)

**Q1.** `Reliability` During a regional capacity event your app sees overloaded errors from the primary deployment. Some requests also end with a safety refusal, and a few hit the context-window limit. Which fallback design is correct?

- **A.** Retry every failure on a different region and model.
- **B.** Back off and fail over overloaded/rate-limited requests to a secondary region or platform with feature parity checks; do not "retry around" refusals; handle context-window stops by trimming or compacting input.
- **C.** Return cached answers for all failures.
- **D.** Increase max_tokens.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Логика резервного перехода (fallback) должна различать классы сбоев. Отказы по безопасности не связаны с нехваткой ресурсов — их не нужно перенаправлять в другой регион в попытке получить другой ответ. Остановки из-за переполнения контекстного окна требуют изменения входных данных.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20During%20a%20regional%20capacity%20event%20your%20app%20sees%20overloaded%20errors%20from%20the%20primary%20deployment.%20Some%20requests%20also%20end%20with%20a%20safety%20refusal%2C%20and%20a%20few%20hit%20the%20context-window%20limit.%20Which%20fallback%20design%20is%20correct%3F%20Options%3A%20A%29%20Retry%20every%20failure%20on%20a%20different%20region%20and%20model.%20B%29%20Back%20off%20and%20fail%20over%20overloaded%2Frate-limited%20requests%20to%20a%20secondary%20region%20or%20platform%20with%20feature%20parity%20checks%3B%20do%20not%20%22retry%20around%22%20refusals%3B%20handle%20context-window%20stops%20by%20trimming%20or%20compacting%20input.%20C%29%20Return%20cached%20answers%20for%20all%20failures.%20D%29%20Increase%20max_tokens.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>


**Q2.** `Observability` A model upgrade shipped last week. Error rates are flat, but customer complaints about answer quality rose. Which instrumentation gap most likely let this through?

- **A.** Missing CPU metrics.
- **B.** No quality SLI or drift monitoring (e.g. sampled online evals or judge scores) tied to model version.
- **C.** No uptime alert.
- **D.** No log rotation.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Снижение качества не видно по метрикам доли ошибок. Тебе нужны SLI качества и мониторинг дрейфа, разбитые по версиям модели.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20A%20model%20upgrade%20shipped%20last%20week.%20Error%20rates%20are%20flat%2C%20but%20customer%20complaints%20about%20answer%20quality%20rose.%20Which%20instrumentation%20gap%20most%20likely%20let%20this%20through%3F%20Options%3A%20A%29%20Missing%20CPU%20metrics.%20B%29%20No%20quality%20SLI%20or%20drift%20monitoring%20%28e.g.%20sampled%20online%20evals%20or%20judge%20scores%29%20tied%20to%20model%20version.%20C%29%20No%20uptime%20alert.%20D%29%20No%20log%20rotation.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>


**Q3.** `Evals` Your CI eval suite has passed 100% for three months while production issues continue. What is the most likely problem?

- **A.** The model is perfect.
- **B.** The suite is saturated or no longer representative (coverage gaps, contamination); refresh it from production failures and add harder cases.
- **C.** CI is too slow.
- **D.** The judge model is too large.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Набор тестов, который всегда проходит на 100%, перестаёт выявлять проблемы. Поддерживай его актуальность: добавляй примеры из инцидентов и реального трафика.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20Your%20CI%20eval%20suite%20has%20passed%20100%25%20for%20three%20months%20while%20production%20issues%20continue.%20What%20is%20the%20most%20likely%20problem%3F%20Options%3A%20A%29%20The%20model%20is%20perfect.%20B%29%20The%20suite%20is%20saturated%20or%20no%20longer%20representative%20%28coverage%20gaps%2C%20contamination%29%3B%20refresh%20it%20from%20production%20failures%20and%20add%20harder%20cases.%20C%29%20CI%20is%20too%20slow.%20D%29%20The%20judge%20model%20is%20too%20large.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>


**Q4.** `Security` An email-triage agent can read the company inbox, browse links in emails and send replies. Which risk does this combination create, and what is the strongest mitigation?

- **A.** Latency; add caching.
- **B.** Exfiltration via injected instructions (private data + untrusted input + external communication); remove or gate the outbound capability with human approval and restrict link fetching.
- **C.** Cost; use Haiku.
- **D.** Hallucination; add citations.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Тройка «приватные данные + недоверенный контент + внешний канал» — классический путь утечки данных. Разорви эту цепочку детерминированно.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20An%20email-triage%20agent%20can%20read%20the%20company%20inbox%2C%20browse%20links%20in%20emails%20and%20send%20replies.%20Which%20risk%20does%20this%20combination%20create%2C%20and%20what%20is%20the%20strongest%20mitigation%3F%20Options%3A%20A%29%20Latency%3B%20add%20caching.%20B%29%20Exfiltration%20via%20injected%20instructions%20%28private%20data%20%2B%20untrusted%20input%20%2B%20external%20communication%29%3B%20remove%20or%20gate%20the%20outbound%20capability%20with%20human%20approval%20and%20restrict%20link%20fetching.%20C%29%20Cost%3B%20use%20Haiku.%20D%29%20Hallucination%3B%20add%20citations.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>


**Q5.** `Fleet ops` Your team wants AI code review to block merges. What rollout is recommended?

- **A.** Turn on blocking immediately for all repos.
- **B.** Run it in shadow mode, compare its findings with human reviewers, calibrate criteria, then gate merges once agreement is acceptable.
- **C.** Let developers choose to ignore it.
- **D.** Only use it on weekends.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** В программе экзамена явно указаны теневой режим (shadow mode) и калибровка по проверке человеком до того, как ревью начнёт блокировать слияния.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20Your%20team%20wants%20AI%20code%20review%20to%20block%20merges.%20What%20rollout%20is%20recommended%3F%20Options%3A%20A%29%20Turn%20on%20blocking%20immediately%20for%20all%20repos.%20B%29%20Run%20it%20in%20shadow%20mode%2C%20compare%20its%20findings%20with%20human%20reviewers%2C%20calibrate%20criteria%2C%20then%20gate%20merges%20once%20agreement%20is%20acceptable.%20C%29%20Let%20developers%20choose%20to%20ignore%20it.%20D%29%20Only%20use%20it%20on%20weekends.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>


**Q6.** `Cost` Analysis shows 70% of spend comes from a few long agent sessions with cache hit rates under 10%. What should you check first?

- **A.** Switch every request to the cheapest model.
- **B.** Whether something early in the prompt (timestamps, reordered tools, changing instructions) is invalidating the cache prefix; restructure so stable content precedes dynamic content.
- **C.** Raise rate limits.
- **D.** Turn off streaming.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Низкая доля попаданий в кэш в длинных сессиях обычно означает, что префикс промпта меняется на каждом ходу. Сначала исправь порядок блоков, а уже потом переходи на более дешёвые модели.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20Analysis%20shows%2070%25%20of%20spend%20comes%20from%20a%20few%20long%20agent%20sessions%20with%20cache%20hit%20rates%20under%2010%25.%20What%20should%20you%20check%20first%3F%20Options%3A%20A%29%20Switch%20every%20request%20to%20the%20cheapest%20model.%20B%29%20Whether%20something%20early%20in%20the%20prompt%20%28timestamps%2C%20reordered%20tools%2C%20changing%20instructions%29%20is%20invalidating%20the%20cache%20prefix%3B%20restructure%20so%20stable%20content%20precedes%20dynamic%20content.%20C%29%20Raise%20rate%20limits.%20D%29%20Turn%20off%20streaming.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>


**Q7.** `Incidents` After rolling back a bad prompt version that caused wrong refunds, what is the most valuable follow-up?

- **A.** Close the ticket.
- **B.** Write a blameless postmortem and add the failing cases to the regression suite and a monitor so the same failure is caught pre-release next time.
- **C.** Ban prompt changes.
- **D.** Switch providers.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Циклы обучения на инцидентах превращают сбои в evals и покрытие мониторингом.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20After%20rolling%20back%20a%20bad%20prompt%20version%20that%20caused%20wrong%20refunds%2C%20what%20is%20the%20most%20valuable%20follow-up%3F%20Options%3A%20A%29%20Close%20the%20ticket.%20B%29%20Write%20a%20blameless%20postmortem%20and%20add%20the%20failing%20cases%20to%20the%20regression%20suite%20and%20a%20monitor%20so%20the%20same%20failure%20is%20caught%20pre-release%20next%20time.%20C%29%20Ban%20prompt%20changes.%20D%29%20Switch%20providers.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>


**Q8.** `Architecture` A research agent must run for hours and survive pod restarts. What is essential?

- **A.** A bigger context window.
- **B.** Checkpointing of agent state and tool progress to durable storage with resumable sessions and idempotent tools.
- **C.** More subagents.
- **D.** A higher temperature.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Для надёжного выполнения (durable execution) нужны контрольные точки, возобновляемость и идемпотентность, чтобы при перезапусках побочные эффекты не повторялись.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20A%20research%20agent%20must%20run%20for%20hours%20and%20survive%20pod%20restarts.%20What%20is%20essential%3F%20Options%3A%20A%29%20A%20bigger%20context%20window.%20B%29%20Checkpointing%20of%20agent%20state%20and%20tool%20progress%20to%20durable%20storage%20with%20resumable%20sessions%20and%20idempotent%20tools.%20C%29%20More%20subagents.%20D%29%20A%20higher%20temperature.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>


После сдачи: бейдж Credly «Claude Certified Developer - Professional» (в списке навыков: AI Agent Security, AI Incident Response, Agent Fleet Operations, Claude Reliability, Cost and Latency, LLM Evaluation, LLM Observability, Multi-Agent Orchestration).

[![Quiz me on this exam](https://img.shields.io/badge/Quiz_me_on_this_exam-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20preparing%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Quiz%20me%20on%20all%20eight%20domains%20in%20proportion%20to%20their%20weights%3A%20Advanced%20Agent%20Architecture%20and%20Orchestration%20%2817%25%29%2C%20Production%20Integration%2C%20Reliability%2C%20and%20Knowledge%20Grounding%20%2820%25%29%2C%20Observability%20and%20Production%20Monitoring%20%2812%25%29%2C%20Advanced%20Debugging%20and%20Incident%20Response%20%2810%25%29%2C%20Evaluation%20Engineering%20and%20Quality%20Assurance%20%2812%25%29%2C%20Cost%20and%20Latency%20Optimization%20at%20Scale%20%288%25%29%2C%20Runtime%20Guardrails%20and%20Production%20Security%20%2811%25%29%2C%20Agent%20Fleet%20Operations%20for%20Software%20Delivery%20%2810%25%29.%20Ask%20one%20scenario-based%20multiple-choice%20question%20at%20a%20time%20in%20the%20style%20of%20the%20real%20exam%2C%20wait%20for%20my%20answer%2C%20then%20explain%20why%20each%20option%20is%20right%20or%20wrong%20in%20simple%20words.%20Keep%20score%20and%20focus%20on%20my%20weak%20spots.%20Please%20answer%20in%20Russian.)



## Больше тренировочных вопросов (набор 2)

20 дополнительных вопросов, написанных для этого репозитория по открытым целям экзамена. Тот же формат, новые сценарии.

**Q9.** `1. Advanced Agent Architecture` A long-running research agent crashes at hour three and restarts from zero. What should the architecture add?

- **A.** Durable execution: checkpoints and resumable sessions.
- **B.** A bigger context window.
- **C.** A higher temperature.
- **D.** More subagents.

<details><summary><b>Показать ответ</b></summary>

**Ответ: A.** Контрольные точки и сохранение сессий позволяют продолжить работу вместо полного перезапуска.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20A%20long-running%20research%20agent%20crashes%20at%20hour%20three%20and%20restarts%20from%20zero.%20What%20should%20the%20architecture%20add%3F%20Options%3A%20A%29%20Durable%20execution%3A%20checkpoints%20and%20resumable%20sessions.%20B%29%20A%20bigger%20context%20window.%20C%29%20A%20higher%20temperature.%20D%29%20More%20subagents.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q10.** `1. Advanced Agent Architecture` An agent has 400 tools and tool selection quality is falling. What is the best fix?

- **A.** Remove the system prompt.
- **B.** Describe every tool in more detail in the prompt.
- **C.** Use a smaller model.
- **D.** Keep the catalog out of context and use tool search / progressive discovery.

<details><summary><b>Показать ответ</b></summary>

**Ответ: D.** Большие каталоги инструментов лучше подгружать по запросу, а не загружать целиком заранее.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20An%20agent%20has%20400%20tools%20and%20tool%20selection%20quality%20is%20falling.%20What%20is%20the%20best%20fix%3F%20Options%3A%20A%29%20Remove%20the%20system%20prompt.%20B%29%20Describe%20every%20tool%20in%20more%20detail%20in%20the%20prompt.%20C%29%20Use%20a%20smaller%20model.%20D%29%20Keep%20the%20catalog%20out%20of%20context%20and%20use%20tool%20search%20%2F%20progressive%20discovery.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q11.** `1. Advanced Agent Architecture` Subagents keep repeating work because each one sees the full conversation. What boundary is missing?

- **A.** Streaming.
- **B.** Rate limits.
- **C.** Context isolation: give each subagent only the task and inputs it needs.
- **D.** A judge model.

<details><summary><b>Показать ответ</b></summary>

**Ответ: C.** Чёткое делегирование и границы изоляции контекста предотвращают дублирование работы и путаницу.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20Subagents%20keep%20repeating%20work%20because%20each%20one%20sees%20the%20full%20conversation.%20What%20boundary%20is%20missing%3F%20Options%3A%20A%29%20Streaming.%20B%29%20Rate%20limits.%20C%29%20Context%20isolation%3A%20give%20each%20subagent%20only%20the%20task%20and%20inputs%20it%20needs.%20D%29%20A%20judge%20model.%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q12.** `2. Production Integration and Reliability` Your fallback logic retries a safety refusal on a second model. Why is this wrong?

- **A.** The second model is always slower.
- **B.** A refusal is not a transient error; it needs different handling from rate limits and context-window stops.
- **C.** Fallback is never allowed.
- **D.** Refusals are rate limits.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Механизм резервного перехода должен различать лимиты запросов, отказы по безопасности и остановки по контексту, и реагировать на них по-разному.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20Your%20fallback%20logic%20retries%20a%20safety%20refusal%20on%20a%20second%20model.%20Why%20is%20this%20wrong%3F%20Options%3A%20A%29%20The%20second%20model%20is%20always%20slower.%20B%29%20A%20refusal%20is%20not%20a%20transient%20error%3B%20it%20needs%20different%20handling%20from%20rate%20limits%20and%20context-window%20stops.%20C%29%20Fallback%20is%20never%20allowed.%20D%29%20Refusals%20are%20rate%20limits.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q13.** `2. Production Integration and Reliability` During a traffic spike, requests pile up and time out. Which control protects the system?

- **A.** Disabling logs.
- **B.** Queueing with backpressure and per-tenant quotas.
- **C.** Unlimited retries.
- **D.** A longer system prompt.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Обратное давление (backpressure) и квоты не дают одному тенанту или всплеску нагрузки положить всю систему.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20During%20a%20traffic%20spike%2C%20requests%20pile%20up%20and%20time%20out.%20Which%20control%20protects%20the%20system%3F%20Options%3A%20A%29%20Disabling%20logs.%20B%29%20Queueing%20with%20backpressure%20and%20per-tenant%20quotas.%20C%29%20Unlimited%20retries.%20D%29%20A%20longer%20system%20prompt.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q14.** `2. Production Integration and Reliability` A RAG system returns the right documents but answers still miss key facts. Which stage do you inspect next?

- **A.** DNS.
- **B.** Generation and grounding: how retrieved text is used and cited.
- **C.** The load balancer.
- **D.** Embedding model.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Диагностируй сбои поиска по этапам: если найдены нужные документы, проблема в том, как ответ модели на них опирается.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20A%20RAG%20system%20returns%20the%20right%20documents%20but%20answers%20still%20miss%20key%20facts.%20Which%20stage%20do%20you%20inspect%20next%3F%20Options%3A%20A%29%20DNS.%20B%29%20Generation%20and%20grounding%3A%20how%20retrieved%20text%20is%20used%20and%20cited.%20C%29%20The%20load%20balancer.%20D%29%20Embedding%20model.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q15.** `2. Production Integration and Reliability` You are rolling out a new prompt version to all tenants. What is the safest approach?

- **A.** Deploy on Friday night.
- **B.** Switch everyone at once.
- **C.** Progressive rollout with monitoring and a tested rollback path.
- **D.** Announce it and hope.

<details><summary><b>Показать ответ</b></summary>

**Ответ: C.** Версионирование промптов, поэтапная раскатка и проверенный откат ограничивают масштаб возможных последствий.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20You%20are%20rolling%20out%20a%20new%20prompt%20version%20to%20all%20tenants.%20What%20is%20the%20safest%20approach%3F%20Options%3A%20A%29%20Deploy%20on%20Friday%20night.%20B%29%20Switch%20everyone%20at%20once.%20C%29%20Progressive%20rollout%20with%20monitoring%20and%20a%20tested%20rollback%20path.%20D%29%20Announce%20it%20and%20hope.%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q16.** `3. Observability and Monitoring` You need to see which tool call made an agent run slow. What gives you that?

- **A.** Average latency per day.
- **B.** A weekly survey.
- **C.** CPU graphs only.
- **D.** Distributed traces of the agent loop and each tool call.

<details><summary><b>Показать ответ</b></summary>

**Ответ: D.** Трассировки показывают каждый шаг цикла, а средние значения скрывают, на что именно ушло время.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20You%20need%20to%20see%20which%20tool%20call%20made%20an%20agent%20run%20slow.%20What%20gives%20you%20that%3F%20Options%3A%20A%29%20Average%20latency%20per%20day.%20B%29%20A%20weekly%20survey.%20C%29%20CPU%20graphs%20only.%20D%29%20Distributed%20traces%20of%20the%20agent%20loop%20and%20each%20tool%20call.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q17.** `3. Observability and Monitoring` Zero data retention applies to a customer. What does that mean for logging prompts and outputs?

- **A.** Stop all monitoring.
- **B.** Content capture must respect the privacy limit; rely on metadata and metrics instead.
- **C.** Store content in a spreadsheet.
- **D.** Log everything as usual.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Наблюдаемость должна учитывать ограничения приватности, такие как нулевое хранение данных (ZDR).

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20Zero%20data%20retention%20applies%20to%20a%20customer.%20What%20does%20that%20mean%20for%20logging%20prompts%20and%20outputs%3F%20Options%3A%20A%29%20Stop%20all%20monitoring.%20B%29%20Content%20capture%20must%20respect%20the%20privacy%20limit%3B%20rely%20on%20metadata%20and%20metrics%20instead.%20C%29%20Store%20content%20in%20a%20spreadsheet.%20D%29%20Log%20everything%20as%20usual.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q18.** `3. Observability and Monitoring` After a model update, answer quality drops slowly over two weeks. What would have caught it early?

- **A.** More dashboards of token counts.
- **B.** Uptime checks.
- **C.** Quality SLIs with drift alerts and a regression eval on the new version.
- **D.** Bigger servers.

<details><summary><b>Показать ответ</b></summary>

**Ответ: C.** Отслеживай качество, а не только доступность, и при обновлении модели перезапускай регрессионные evals.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20After%20a%20model%20update%2C%20answer%20quality%20drops%20slowly%20over%20two%20weeks.%20What%20would%20have%20caught%20it%20early%3F%20Options%3A%20A%29%20More%20dashboards%20of%20token%20counts.%20B%29%20Uptime%20checks.%20C%29%20Quality%20SLIs%20with%20drift%20alerts%20and%20a%20regression%20eval%20on%20the%20new%20version.%20D%29%20Bigger%20servers.%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q19.** `4. Debugging and Incident Response` A multi-agent run gives a wrong final answer only sometimes. What is the first step?

- **A.** Blame the model.
- **B.** Rewrite all prompts.
- **C.** Restart the service.
- **D.** Use traces to isolate whether the fault started in model output, the harness, a tool or the data.

<details><summary><b>Показать ответ</b></summary>

**Ответ: D.** Сначала локализуй источник сбоя, прежде чем что-то менять: при недетерминированных ошибках нужны факты из трассировок.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20A%20multi-agent%20run%20gives%20a%20wrong%20final%20answer%20only%20sometimes.%20What%20is%20the%20first%20step%3F%20Options%3A%20A%29%20Blame%20the%20model.%20B%29%20Rewrite%20all%20prompts.%20C%29%20Restart%20the%20service.%20D%29%20Use%20traces%20to%20isolate%20whether%20the%20fault%20started%20in%20model%20output%2C%20the%20harness%2C%20a%20tool%20or%20the%20data.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q20.** `4. Debugging and Incident Response` An incident is fixed. What makes sure it does not return unnoticed?

- **A.** Increase the timeout.
- **B.** Delete the logs.
- **C.** A thank-you message.
- **D.** Turn it into a regression eval and a monitor, and write a postmortem.

<details><summary><b>Показать ответ</b></summary>

**Ответ: D.** Инциденты должны превращаться в регрессионные evals, мониторы и постмортемы.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20An%20incident%20is%20fixed.%20What%20makes%20sure%20it%20does%20not%20return%20unnoticed%3F%20Options%3A%20A%29%20Increase%20the%20timeout.%20B%29%20Delete%20the%20logs.%20C%29%20A%20thank-you%20message.%20D%29%20Turn%20it%20into%20a%20regression%20eval%20and%20a%20monitor%2C%20and%20write%20a%20postmortem.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q21.** `5. Evaluation Engineering` Your eval score is 99% for months, yet users report failures. What is the likely problem?

- **A.** The model is perfect.
- **B.** The judge is too strict.
- **C.** The eval is saturated or does not cover the failing cases.
- **D.** Users are wrong.

<details><summary><b>Показать ответ</b></summary>

**Ответ: C.** Следи за насыщением тестов и пробелами в покрытии; добавляй примеры из реальных сбоев.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20Your%20eval%20score%20is%2099%25%20for%20months%2C%20yet%20users%20report%20failures.%20What%20is%20the%20likely%20problem%3F%20Options%3A%20A%29%20The%20model%20is%20perfect.%20B%29%20The%20judge%20is%20too%20strict.%20C%29%20The%20eval%20is%20saturated%20or%20does%20not%20cover%20the%20failing%20cases.%20D%29%20Users%20are%20wrong.%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q22.** `5. Evaluation Engineering` An LLM judge prefers longer answers regardless of quality. What is this and how do you fix it?

- **A.** Verbosity bias; adjust the rubric and recalibrate against human labels.
- **B.** Drift; restart the judge.
- **C.** Nothing to fix.
- **D.** Position bias; shuffle options.

<details><summary><b>Показать ответ</b></summary>

**Ответ: A.** У LLM-судей бывают смещения, например к многословию или позиции ответа; их исправляют доработкой критериев оценки и калибровкой по разметке людей.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20An%20LLM%20judge%20prefers%20longer%20answers%20regardless%20of%20quality.%20What%20is%20this%20and%20how%20do%20you%20fix%20it%3F%20Options%3A%20A%29%20Verbosity%20bias%3B%20adjust%20the%20rubric%20and%20recalibrate%20against%20human%20labels.%20B%29%20Drift%3B%20restart%20the%20judge.%20C%29%20Nothing%20to%20fix.%20D%29%20Position%20bias%3B%20shuffle%20options.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q23.** `5. Evaluation Engineering` Which gate belongs in CI before a prompt change ships?

- **A.** A spelling check only.
- **B.** Manager approval only.
- **C.** No gate.
- **D.** The regression suite and groundedness checks must pass.

<details><summary><b>Показать ответ</b></summary>

**Ответ: D.** Критерии релиза в CI останавливают регрессии до того, как они дойдут до пользователей.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20Which%20gate%20belongs%20in%20CI%20before%20a%20prompt%20change%20ships%3F%20Options%3A%20A%29%20A%20spelling%20check%20only.%20B%29%20Manager%20approval%20only.%20C%29%20No%20gate.%20D%29%20The%20regression%20suite%20and%20groundedness%20checks%20must%20pass.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q24.** `6. Cost and Latency` Users complain the chat feels slow even though total time is fine. Which metric matters most?

- **A.** Time to first token; stream the response.
- **B.** Total tokens.
- **C.** Monthly cost.
- **D.** Cache size.

<details><summary><b>Показать ответ</b></summary>

**Ответ: A.** Воспринимаемая скорость зависит от времени до первого токена; здесь помогает стриминг ответа.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20Users%20complain%20the%20chat%20feels%20slow%20even%20though%20total%20time%20is%20fine.%20Which%20metric%20matters%20most%3F%20Options%3A%20A%29%20Time%20to%20first%20token%3B%20stream%20the%20response.%20B%29%20Total%20tokens.%20C%29%20Monthly%20cost.%20D%29%20Cache%20size.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q25.** `6. Cost and Latency` Most requests are simple and a few are hard. Which design cuts cost without hurting quality?

- **A.** Send everything to the largest model.
- **B.** Turn off caching.
- **C.** Send everything to the smallest model.
- **D.** Route simple requests to a small model and escalate hard ones (a cascade).

<details><summary><b>Показать ответ</b></summary>

**Ответ: D.** Маршрутизация и каскады моделей приводят стоимость в соответствие со сложностью задачи.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20Most%20requests%20are%20simple%20and%20a%20few%20are%20hard.%20Which%20design%20cuts%20cost%20without%20hurting%20quality%3F%20Options%3A%20A%29%20Send%20everything%20to%20the%20largest%20model.%20B%29%20Turn%20off%20caching.%20C%29%20Send%20everything%20to%20the%20smallest%20model.%20D%29%20Route%20simple%20requests%20to%20a%20small%20model%20and%20escalate%20hard%20ones%20%28a%20cascade%29.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q26.** `7. Runtime Guardrails and Security` An agent can read private data, read untrusted web pages and send emails. Why is this combination dangerous?

- **A.** It cannot be logged.
- **B.** An injected instruction can make it send private data out.
- **C.** It uses too many tokens.
- **D.** It is slow.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Приватные данные плюс недоверенный ввод плюс внешняя коммуникация — классический путь утечки данных.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20An%20agent%20can%20read%20private%20data%2C%20read%20untrusted%20web%20pages%20and%20send%20emails.%20Why%20is%20this%20combination%20dangerous%3F%20Options%3A%20A%29%20It%20cannot%20be%20logged.%20B%29%20An%20injected%20instruction%20can%20make%20it%20send%20private%20data%20out.%20C%29%20It%20uses%20too%20many%20tokens.%20D%29%20It%20is%20slow.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q27.** `7. Runtime Guardrails and Security` Agents use long-lived static API keys stored in config files. What is the better pattern?

- **A.** Email keys to the team.
- **B.** Put the key in the prompt.
- **C.** Workload identity federation with least-privilege access and audit logs.
- **D.** Share one key across all agents.

<details><summary><b>Показать ответ</b></summary>

**Ответ: C.** Короткоживущая федеративная идентификация по принципу минимальных прав (least privilege) надёжнее статических ключей.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20Agents%20use%20long-lived%20static%20API%20keys%20stored%20in%20config%20files.%20What%20is%20the%20better%20pattern%3F%20Options%3A%20A%29%20Email%20keys%20to%20the%20team.%20B%29%20Put%20the%20key%20in%20the%20prompt.%20C%29%20Workload%20identity%20federation%20with%20least-privilege%20access%20and%20audit%20logs.%20D%29%20Share%20one%20key%20across%20all%20agents.%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>

**Q28.** `8. Agent Fleet Operations` Five coding agents edit the same repository in parallel and overwrite each other. What fixes it?

- **A.** Give them all the same branch.
- **B.** Give each agent its own git worktree and define a merge strategy.
- **C.** Run them one at a time forever.
- **D.** Disable version control.

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Изолированные `git worktree` и продуманная стратегия слияния позволяют агентам безопасно работать параллельно.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20%28CCDV-P%29%20exam.%20Practice%20question%3A%20Five%20coding%20agents%20edit%20the%20same%20repository%20in%20parallel%20and%20overwrite%20each%20other.%20What%20fixes%20it%3F%20Options%3A%20A%29%20Give%20them%20all%20the%20same%20branch.%20B%29%20Give%20each%20agent%20its%20own%20git%20worktree%20and%20define%20a%20merge%20strategy.%20C%29%20Run%20them%20one%20at%20a%20time%20forever.%20D%29%20Disable%20version%20control.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>


---

**[🏠 Главная](../README.md)** · **[🧭 С чего начать](../start-here.md)** · **[📝 Экзамены](README.md)** · **[🏅 Бейджи](../badges/README.md)** · **[🎓 Бесплатные курсы](../free-courses.md)** · **[📋 Правила экзамена](../exam-rules.md)** · **[💬 Советы](../community-tips.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-certifications?style=for-the-badge&logo=github&label=Star&color=d97757)](https://github.com/RitOnchain/awesome-claude-certifications)

<sub>Автор: [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Факты проверены 2026-12-15 · **Неофициальный гайд**, не связан с Anthropic и не одобрен ею · Тренировочные вопросы оригинальные, не с реального экзамена · [Сообщить об ошибке](https://github.com/RitOnchain/awesome-claude-certifications/issues/new/choose)</sub>
