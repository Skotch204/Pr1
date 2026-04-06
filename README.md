# Практика 1

Учебный мини-проект по теме **«Безопасность в жилых комплексах и городских кварталах»**.

## Содержимое

- `docs/security_architecture_report.md` — краткий отчёт, диаграммы, C4 и сравнение архитектур.
- `main.py` — точка входа в консольное приложение.
- `src/security_system/presentation.py` — слой Presentation.
- `src/security_system/business_logic.py` — слой Business Logic.
- `src/security_system/data_access.py` — слой Data Access.

## Запуск

```bash
python main.py
```

## Краткое разделение слоёв

- `Presentation` отвечает за консольное меню и взаимодействие с пользователем.
- `Business Logic` реализует операции над инцидентами и патрульными задачами.
- `Data Access` хранит данные в памяти и имитирует базу данных.
