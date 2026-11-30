# solution/

Рішення складається з двох частин одного пайплайну на базі Claude (рівень 3, AI-агент з інструментами).

```
solution/
  upwork-profile-refresh/
    routine.md            промпт і розклад щоденної задачі (агент + Upwork MCP)
    check_overview.py     guardrail: дозволяє лише перестановку слів і зміну дати
    test_check_overview.py  тести guardrail (6 випадків)
    examples/overview_reordered.txt  приклад коректно переставленого опису
  dev-pipeline/
    CLAUDE.md             мої глобальні правила Claude Code
    README.md             які плагіни та скіли використовуються і як їх встановити
    orchestrator-prompt-template.md   шаблон фазового промпту
  scripts/
    claude_commit_stats.sh  статистика комітів, зроблених з Claude (докази використання)
```

## Запуск

Для скриптів потрібно: Python 3.10+, git, bash, без сторонніх пакетів. Для агентів (пункти 2 і 3): підписка Claude і Claude Code.

### 1. Guardrail для оновлення профілю

```bash
cd solution/upwork-profile-refresh
python3 check_overview.py ../../evidence/profile-2026-11-30/overview.txt examples/overview_reordered.txt \
  --old-title "Next.js Supabase SaaS developer Full Stack Developer MVP development" \
  --new-title "Supabase Next.js MVP development SaaS developer Full Stack Developer"
```

Exit code 0 і `PASS`, якщо змінено лише порядок і дату; 1 і список доданих/видалених слів інакше.

Тести:

```bash
cd solution/upwork-profile-refresh
python3 -m unittest -v test_check_overview
```

### 2. Щоденна задача

Потрібні: підписка Claude з запланованими задачами і підключений Upwork connector.
Створити заплановану задачу з розкладом і промптом з `routine.md`. Агент сам викликає Upwork MCP і робить перевірку з кроку 5.

### 3. Пайплайн розробки

Потрібен Claude Code.

Встановити плагіни з `dev-pipeline/README.md`, відкрити проєкт у Claude Code і вставити заповнений `orchestrator-prompt-template.md`.

### 4. Статистика комітів

```bash
./scripts/claude_commit_stats.sh --since 2026-01-01 <repo1> <repo2>
```

Виводить CSV: всього комітів, скільки з `Co-Authored-By: Claude`, частка, дати першого/останнього.
