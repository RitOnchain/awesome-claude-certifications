<sub>Неофициальный русский перевод гайда [@RitOnchain](https://x.com/RitOnchain) из репозитория [awesome-claude-certifications](https://github.com/RitOnchain/awesome-claude-certifications) (коммит `e4dae76`, дата перевода: 2026-12-15). Текст распространяется по лицензии [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Гайд не связан с Anthropic и не одобрен ею.</sub>

**[🏠 Главная](../README.md)** · **[🧭 Начало](../start-here.md)** · **[📝 Экзамены](../exams/README.md)** · **[🏅 Бейджи](README.md)** · **[🎓 Бесплатные курсы](../free-courses.md)** · **[📋 Правила экзаменов](../exam-rules.md)** · **[💬 Советы](../community-tips.md)**

# Claude Partner Badge: Claude Code

> Бесплатный партнёрский учебный трек с итоговым практическим проектом (capstone) и тестом из 34 вопросов.

[![Ask Claude about this badge](https://img.shields.io/badge/Ask_Claude_about_this_badge-d97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Explain%20the%20Claude%20Partner%20Badge%3A%20Claude%20Code%20in%20simple%20words%3A%20what%20it%20is%2C%20who%20can%20get%20it%2C%20the%20steps%20to%20earn%20it%20and%20how%20to%20prepare.%20Then%20ask%20about%20my%20role%20and%20tell%20me%20if%20it%20fits%20me%20and%20what%20to%20do%20first.%20Please%20answer%20in%20Russian.)

| <img src="../../assets/img/image6.png" width="270"> | <img src="../../assets/img/image17.png" width="270"> |
|---|---|
| Бейдж Credly | Иллюстрация учебного трека |

<sub>Claude Partner Badge: Claude Code (официальное изображение Credly и иллюстрация трека в Partner Academy).</sub>
> [!IMPORTANT]
> **Что это (и чем оно не является)**
>
> Бесплатный учебный трек в свободном темпе на Partner Academy только для партнёров, который завершается итоговым проектом (capstone) и онлайн-тестом. Это НЕ экзамен Pearson с прокторингом, за него нет платы за сдачу, и на странице Credly он не относится к сертификациям «Claude Certified».
>
> Выдаётся на Credly примерно с 9–10 июля 2026 года. На странице теста этот трек местами называется «Partner Specialization: Claude Code» — это та же самая программа.

## Коротко о главном

| **Кто выдаёт** | Anthropic через Credly |
|---|---|
| **Кто может получить** | Участники Claude Partner Network (с доступом к Partner Academy) |
| **Критерии Credly** | Пройти учебный трек: 8 курсов, итоговый проект (capstone) и тест |
| **Время** | Около 12 часов на курсы плюс около 10–15 часов на практические упражнения и артефакты (официальная оценка) |
| **Тест** | 34 сценарных вопроса с выбором одного или нескольких ответов по всем восьми курсам (официальная страница теста) |
| **Стоимость / попытки** | Бесплатно; до четырёх попыток в год; видимого таймера обратного отсчёта нет; проходной балл после сдачи не показывается. |
| **Навыки Credly** | Claude, Claude Code, Deployment |
| **Ссылки** | [Учебный трек](https://anthropic-partners.skilljar.com/path/partner-badge-claude-code) \| [Тест](https://anthropic-partners.skilljar.com/claude-code-delivery-readiness-assessment) \| [Бейдж Credly](https://www.credly.com/org/anthropic/badge/claude-partner-badge-claude-code) |

## Восемь курсов и итоговый проект (capstone)

| **\#** | **Курс** | **Уроков** | **Что ты будешь уметь** |
|---|---|---|---|
| 1 | Product Foundations | 3 | Объяснять Claude Code, выбирать Haiku/Sonnet/Opus, подбирать один из четырёх путей развёртывания под облачную инфраструктуру клиента |
| 2 | Installation and Environments | 5 | Установка CLI, VS Code и JetBrains, dev-контейнеры, headless-режим в CI (неинтерактивный запуск); что IT-отдел должен подтвердить до дня установки. Артефакт: Installation Configuration Pack |
| 3 | Deployment Architecture | 5 | Четыре пути развёртывания, различия в возможностях, корпоративные прокси, паттерн LLM-шлюза, требования к хранению данных (data residency) и право на ZDR |
| 4 | Configuration and Customization | 5 | Четыре источника конфигурации и их приоритет, области действия `CLAUDE.md`, `settings.json` против `settings.local.json`, свои слэш-команды, стили вывода |
| 5 | Extensibility | 8 | MCP-серверы и списки разрешений, MCP-туннель, Skill (набор инструкций, который Claude Code подгружает по необходимости), жизненный цикл хуков (hook: код, который гарантированно срабатывает на событие агента), субагенты, маркетплейсы плагинов и версионирование |
| 6 | Security and Governance | 6 | `managed-settings.json`, система разрешений, песочница для bash и ограничение файловой системы, SSO (SAML/OIDC), SCIM, списки разрешённых IP, ZDR и сроки хранения, соответствие SOC 2 Type II и HIPAA |
| 7 | Administration and Measurement | 6 | Типы лицензий и роли, Analytics API, Compliance API, конвейер OpenTelemetry, журналы аудита, учёт расходов и лимиты трат |
| 8 | Delivery Methodology | 7 | Оценка сценариев по ROI, проектирование пилотов, снятие базовых метрик, поэтапное внедрение, внутренние амбассадоры (champions), типовые сбои, 30-дневный план запуска |
| C | Capstone | 4 | Четыре пошаговых упражнения: многофайловый рефакторинг, генерация тестов и отладка, CI/CD через GitHub Actions, руководство по устранению неполадок. Сдаётся код, журнал решений и срез метрик |

*Число уроков в каждом курсе указано по отзывам прошедших трек; описания курсов взяты с официальной страницы трека.*

В таблицах выше используется MCP (протокол подключения внешних инструментов и данных).

## Что проверяет тест из 34 вопросов

- Выбор модели и пути развёртывания: подходящий уровень модели под задачу, выбор пути с учётом облачных обязательств клиента и то, чем клиент жертвует, отказываясь от прямого подключения.

- Устранение проблем установки и окружения: зависания, сбои прокси и ошибки сертификатов.

- Конфигурация и управление: какая область настроек побеждает при конфликте; что должно лежать в `CLAUDE.md`, а что в `managed-settings.json`; как обеспечивать политики без лишних ограничений.

- Решения по расширяемости: управление MCP, качественные описания Skill, субагенты против параллельных экземпляров.

- Сценарии по администрированию, метрикам и методологии внедрения.

## План подготовки (2–3 недели в свободном темпе)

- [ ] **Дни 1–3:** Курсы 1–3. Составь собственный документ с выбором развёртывания для двух вымышленных клиентов (один на AWS, другой на Google Cloud).
- [ ] **Дни 4–6:** Курс 4. Создай репозиторий с `CLAUDE.md` уровня компании и репозитория, `settings.json`, `settings.local.json` и двумя своими слэш-командами. Проверь, какая настройка побеждает при конфликте.
- [ ] **Дни 7–9:** Курс 5. Добавь один MCP-сервер, один Skill, два хука (например, форматирование после правки и запрет записи в защищённый путь) и субагента; упакуй всё в плагин.
- [ ] **Дни 10–12:** Курсы 6–7. Напиши `managed-settings.json` для регулируемого клиента; набросай схему конвейера OpenTelemetry и отчёт по расходам на команду.
- [ ] **Дни 13–15:** Курс 8 и упражнения capstone. Веди журнал решений с первого дня — он входит в сдачу проекта.
- [ ] **День 16:** Тест. В каждом сценарии ищи ограничение клиента, которое определяет правильный ответ.

## Практические вопросы (написаны для этого гайда)

**Q1.** `Configuration` A bank wants to guarantee that no developer can connect Claude Code to unapproved MCP servers, regardless of their personal settings. Where does that control belong?

- **A.** Each repo's CLAUDE.md
- **B.** Organisation-managed settings (managed-settings.json) with an MCP allow/deny list
- **C.** Each developer's settings.local.json
- **D.** A slash command

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Управляемые настройки (`managed-settings.json`) стоят на самом верху приоритета и предназначены для принудительных политик; `CLAUDE.md` — это рекомендации, а не жёсткий запрет.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Partner%20Badge%3A%20Claude%20Code.%20Practice%20question%3A%20A%20bank%20wants%20to%20guarantee%20that%20no%20developer%20can%20connect%20Claude%20Code%20to%20unapproved%20MCP%20servers%2C%20regardless%20of%20their%20personal%20settings.%20Where%20does%20that%20control%20belong%3F%20Options%3A%20A%29%20Each%20repo%27s%20CLAUDE.md%20B%29%20Organisation-managed%20settings%20%28managed-settings.json%29%20with%20an%20MCP%20allow%2Fdeny%20list%20C%29%20Each%20developer%27s%20settings.local.json%20D%29%20A%20slash%20command%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>


**Q2.** `Deployment` A client has a large committed spend with its cloud provider and strict data-residency rules. What do you check before recommending a cloud-provider path over going direct?

- **A.** Only the per-token price
- **B.** Feature parity gaps between paths, residency options, and auth/billing implications, because the choice is hard to reverse after rollout
- **C.** Whether developers prefer VS Code
- **D.** Nothing; all paths are identical

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Выбранный путь определяет биллинг, авторизацию, соответствие требованиям (compliance) и доступность функций.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Partner%20Badge%3A%20Claude%20Code.%20Practice%20question%3A%20A%20client%20has%20a%20large%20committed%20spend%20with%20its%20cloud%20provider%20and%20strict%20data-residency%20rules.%20What%20do%20you%20check%20before%20recommending%20a%20cloud-provider%20path%20over%20going%20direct%3F%20Options%3A%20A%29%20Only%20the%20per-token%20price%20B%29%20Feature%20parity%20gaps%20between%20paths%2C%20residency%20options%2C%20and%20auth%2Fbilling%20implications%2C%20because%20the%20choice%20is%20hard%20to%20reverse%20after%20rollout%20C%29%20Whether%20developers%20prefer%20VS%20Code%20D%29%20Nothing%3B%20all%20paths%20are%20identical%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>


**Q3.** `Delivery` Two weeks into a pilot, usage drops after initial excitement. What does the delivery methodology suggest first?

- **A.** Expand the rollout to more teams
- **B.** Revisit the success baseline, re-engage the chosen champions and target concrete workflows with measurable outcomes
- **C.** Switch to a bigger model
- **D.** End the pilot

<details><summary><b>Показать ответ</b></summary>

**Ответ: B.** Внедрением управляют через внутренних амбассадоров (champions), базовые метрики и точечные рабочие процессы; расширение буксующего пилота обычно только ухудшает ситуацию.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Partner%20Badge%3A%20Claude%20Code.%20Practice%20question%3A%20Two%20weeks%20into%20a%20pilot%2C%20usage%20drops%20after%20initial%20excitement.%20What%20does%20the%20delivery%20methodology%20suggest%20first%3F%20Options%3A%20A%29%20Expand%20the%20rollout%20to%20more%20teams%20B%29%20Revisit%20the%20success%20baseline%2C%20re-engage%20the%20chosen%20champions%20and%20target%20concrete%20workflows%20with%20measurable%20outcomes%20C%29%20Switch%20to%20a%20bigger%20model%20D%29%20End%20the%20pilot%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.%20Please%20answer%20in%20Russian.)

</details>


Зачем он нужен: бейдж подтверждает готовность к внедрению Claude Code и публично проверяется на Credly. Партнёрские компании публикуют его как командное достижение (см. страницу [советы кандидатов](../community-tips.md)). Засчитывается ли он и как именно в уровень партнёрства, на прочитанных нами официальных страницах не указано.

---

**[🏠 Главная](../README.md)** · **[🧭 Начало](../start-here.md)** · **[📝 Экзамены](../exams/README.md)** · **[🏅 Бейджи](README.md)** · **[🎓 Бесплатные курсы](../free-courses.md)** · **[📋 Правила экзаменов](../exam-rules.md)** · **[💬 Советы](../community-tips.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-certifications?style=for-the-badge&logo=github&label=Star&color=d97757)](https://github.com/RitOnchain/awesome-claude-certifications)

<sub>Автор [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Факты проверены 2026-12-15 · **Неофициальный гайд**, не связан с Anthropic и не одобрен ею · Практические вопросы оригинальные, не из реального экзамена · [Сообщить об ошибке](https://github.com/RitOnchain/awesome-claude-certifications/issues/new/choose)</sub>
