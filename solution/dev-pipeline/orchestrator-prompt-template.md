# Шаблон промпту-оркестратора

Заповнюється з ТЗ клієнта і вставляється в нову сесію Claude Code у корені проєкту.

```text
Project: @<path to repo root>. Dev server port: <port>.
Spec: @<path to spec.md>  (весь текст ТЗ інлайн, без плейсхолдерів)

Constraints:
- Do not refactor surrounding code.
- Do not add new packages unless required.
- Match existing patterns in @<reference file>.

Phase 1 (structure): <що створити: таблиці/міграції, роути, типи>.
Then verify: run build, lint and tests and show the output. Continue only if all pass.

Phase 2 (logic): <server actions / API / Stripe webhooks / RLS>.
Then verify: run build, lint and tests and show the output. Continue only if all pass.

Phase 3 (UI): <компоненти, стани loading/empty/error, responsive>.
Then verify: run build, lint and tests and show the output. Continue only if all pass.

For bug fixes: Expected: <...>. Actual: <...>. Reproduce first, then fix the root cause.

After done: build, lint, run tests, verify in browser.
```

Людина після цього робить тільки візуальне рев'ю UI, code review диффу і деплой (Vercel preview -> production).
