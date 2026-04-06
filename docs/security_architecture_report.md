# Архитектура учебного проекта

## Тема
**Безопасность в жилых комплексах и городских кварталах**

## 1. Краткая архитектурная диаграмма

### 1.1 Системная архитектура

```mermaid
flowchart LR
    U[Житель / Оператор охраны / Администратор]
    FE[Frontend\nWeb или mobile client]
    BE[Web server / Backend API\nBusiness services]
    DB[(SQL Database\nPostgreSQL)]
    EXT[Внешние системы\nSMS / Push / Домофония / Камеры]

    U --> FE
    FE --> BE
    BE --> DB
    BE --> EXT
```

**Размещение:**
- `Frontend` размещается на веб-сервере или CDN, например `Nginx + static hosting`.
- `Backend API` разворачивается на отдельном сервере приложений, например `Linux VM` с `FastAPI` или `Node.js`.
- `Database` размещается на отдельном сервере БД или в managed-окружении `PostgreSQL`.

### 1.2 Архитектура приложения

```mermaid
flowchart TB
    UI[Presentation Layer\nWeb UI / Mobile UI / Console UI]
    BL[Business Logic Layer\nИнциденты, правила, уведомления]
    DA[Data Access Layer\nRepositories / ORM / SQL queries]
    DB[(Database)]

    UI --> BL
    BL --> DA
    DA --> DB
```

### 1.3 Модульный уровень

```mermaid
flowchart TB
    subgraph Presentation
        UI1[Панель жителя]
        UI2[Панель оператора]
        UI3[Панель администратора]
    end

    subgraph Business
        B1[Управление инцидентами]
        B2[Управление заявками]
        B3[Уведомления]
        B4[Отчёты и аналитика]
    end

    subgraph Data
        D1[IncidentRepository]
        D2[ResidentRepository]
        D3[PatrolRepository]
        D4[AuditLogRepository]
    end

    UI1 --> B1
    UI1 --> B2
    UI2 --> B1
    UI2 --> B3
    UI3 --> B4
    B1 --> D1
    B2 --> D2
    B1 --> D3
    B3 --> D4
    B4 --> D1
```

### 1.4 Краткое описание

Система предназначена для регистрации инцидентов безопасности на территории жилого комплекса, обработки заявок жителей, координации охраны и фиксации истории действий. Пользователи работают через интерфейс фронтенда, все правила маршрутизации заявок и жизненный цикл инцидента находятся в слое бизнес-логики, а хранение данных и журналирование реализуются через слой доступа к данным.

## 2. Слойная архитектура

### 2.1 Функции слоёв

**UI Layer**
- принимает действия пользователя;
- показывает список инцидентов, статусы заявок, уведомления;
- валидирует только базовый формат ввода.

**Business Logic Layer**
- создаёт и изменяет инциденты;
- определяет приоритет и статус;
- назначает патруль или оператора;
- запускает уведомления и формирует отчёты.

**Data Access Layer**
- сохраняет сущности;
- выполняет поиск и фильтрацию;
- инкапсулирует работу с БД;
- ведёт журнал событий.

### 2.2 Доменные сущности и операции

**Resident**
- житель жилого комплекса;
- операции: регистрация обращения, просмотр статуса, подтверждение решения.

**Incident**
- инцидент безопасности: шум, проникновение, неисправность камеры, тревога;
- операции: создать, изменить приоритет, назначить ответственного, закрыть.

**PatrolTask**
- задача для охраны или мобильной группы;
- операции: создать задачу, принять в работу, отметить выполнение.

### 2.3 Тип хранилища

Предпочтительно **SQL-хранилище** (`PostgreSQL`).

**Почему:**
- сущности и связи хорошо структурированы;
- требуются транзакции и согласованность статусов;
- нужны отчёты, фильтрация и связи между жителями, инцидентами и задачами;
- проще поддерживать аудит действий и роли пользователей.

`NoSQL` можно использовать как дополнение для хранения телеметрии от датчиков и потоковых событий, но не как основное учебное хранилище.

## 3. Server-client vs Event-driven

### 3.1 Серверно-клиентская модель

Клиенты отправляют запросы на сервер: создать инцидент, получить список активных тревог, обновить статус. Сервер централизованно хранит сообщения и данные в БД, применяет бизнес-правила и возвращает ответ. Это простой и понятный вариант для CRUD-сценариев.

### 3.2 Event-driven модель

В event-driven варианте действия оформляются как события:
- `IncidentReported`
- `PatrolAssigned`
- `IncidentResolved`
- `CameraOfflineDetected`

События публикуются в брокер сообщений, а отдельные обработчики реагируют на них: сервис уведомлений отправляет push, сервис аналитики обновляет статистику, сервис охраны создаёт задачу патрулю.

```mermaid
flowchart LR
    Client[Клиент]
    API[API Gateway]
    BUS[Event Bus]
    INC[Incident Service]
    NOTIF[Notification Service]
    ANALYTICS[Analytics Service]

    Client --> API
    API --> INC
    INC --> BUS
    BUS --> NOTIF
    BUS --> ANALYTICS
```

### 3.3 Где event-driven лучше

- при массовых уведомлениях жителям и охране;
- при интеграции с датчиками, камерами, домофонами;
- при асинхронной аналитике и журналировании без блокировки основного запроса.

### 3.4 Где client-server проще

- в небольшом учебном проекте с одним сервером;
- в CRUD-операциях со списком инцидентов и заявок;
- когда важнее простота отладки, чем масштабируемость интеграций.

## 4. Мини-проект с разделением на слои

### 4.1 Мини-диаграмма

```mermaid
classDiagram
    class ConsoleUI {
        +run()
        +show_menu()
    }

    class SecurityService {
        +report_incident()
        +assign_patrol()
        +resolve_incident()
        +list_active_incidents()
    }

    class InMemorySecurityRepository {
        +add_incident()
        +get_incident()
        +list_incidents()
        +save_patrol_task()
    }

    ConsoleUI --> SecurityService
    SecurityService --> InMemorySecurityRepository
```

### 4.2 Распределение ответственности

- `Presentation`: консольное меню, ввод команд, вывод результатов.
- `Business Logic`: правила работы с инцидентами и задачами патруля.
- `Data Access`: имитация базы данных в памяти.

## 5. Как модульная архитектура отражается на приложении

### 5.1 Подсистемы

- модуль управления инцидентами;
- модуль заявок жителей;
- модуль патрульных задач;
- модуль уведомлений;
- модуль отчётности и аудита.

### 5.2 Как они укладываются в слои

**Business Logic Layer**
- IncidentService
- RequestService
- PatrolService
- NotificationOrchestrator
- ReportingService

**Data Access Layer**
- IncidentRepository
- ResidentRepository
- PatrolRepository
- AuditRepository

**Отдельное взаимодействие**
- интеграция с SMS/push и системами видеонаблюдения может быть вынесена в отдельные адаптеры или интеграционные сервисы.

### 5.3 UML-вид модулей

```mermaid
flowchart TB
    subgraph BLL[Business Logic]
        I[Incident Service]
        R[Resident Request Service]
        P[Patrol Service]
        N[Notification Service]
    end

    subgraph DAL[Data Access]
        IR[Incident Repository]
        RR[Resident Repository]
        PR[Patrol Repository]
        AR[Audit Repository]
    end

    subgraph EXT[External Adapters]
        SMS[SMS / Push Adapter]
        CAM[Camera / Sensor Adapter]
    end

    I --> IR
    R --> RR
    P --> PR
    N --> AR
    N --> SMS
    I --> CAM
```

## 6. Уменьшенная C4-модель

### 6.1 Context

```mermaid
flowchart LR
    Resident[Житель]
    Guard[Оператор охраны]
    Admin[Администратор]
    System[Система безопасности ЖК]
    External[Сервис уведомлений / камеры]

    Resident --> System
    Guard --> System
    Admin --> System
    System --> External
```

### 6.2 Container

```mermaid
flowchart LR
    User[Пользователь]
    Frontend[Frontend App]
    Backend[Backend Service]
    Database[(PostgreSQL)]

    User --> Frontend
    Frontend --> Backend
    Backend --> Database
```

### 6.3 Component

```mermaid
flowchart TB
    API[Presentation Components]
    SERVICES[Business Components]
    REPOS[Data Access Components]

    API --> SERVICES
    SERVICES --> REPOS
```

### 6.4 Сравнение с классической трёхслойной архитектурой

C4-модель показывает систему снаружи внутрь: контекст, контейнеры, компоненты. Классическая трёхслойная архитектура фокусируется на внутреннем разделении ответственности внутри приложения. Для данного проекта они хорошо дополняют друг друга: `C4` объясняет разбиение системы, а `Presentation / Business Logic / Data Access` объясняет внутреннюю структуру бэкенда.

## Вывод

Для темы безопасности жилых комплексов базовой и наиболее рациональной является трёхслойная архитектура с SQL-хранилищем и центральным сервером приложений. Event-driven подход полезен как следующий этап развития, если системе нужны интеграции с датчиками, массовые уведомления и асинхронная обработка событий.
