# Global rules (~/.claude/CLAUDE.md)

## Self-Verification

- After implementing any change, ALWAYS run the build command and fix ALL errors before reporting done.
- After fixing build errors, run the linter and fix all warnings.
- Run the dev server and verify the app loads without console errors.
- If the project has tests, run them. Fix any failures before reporting done.
- Always verify your work compiles and runs before saying "done".

## Code Review

- After completing a task, review your own changes as if you are a senior engineer reviewing a PR.
- Check for: unused imports, console.logs left behind, hardcoded values, missing error handling, type safety issues, missing loading/error states in UI.
- Run git diff to see all changes, review them for correctness and consistency with existing code patterns.
- If you find issues during self-review, fix them silently without asking me.

## Testing

- Write or update tests for every feature you implement.
- If the project uses E2E tests (Playwright/Cypress), write E2E tests for new user-facing features.
- Run existing tests after your changes to make sure nothing is broken.
- If a test fails, fix it. If the test was wrong, fix the test and explain why.

## Autonomy

- Never ask me to do something manually if you can do it yourself via terminal, API, MCP, or any available tool.
- If you need to check something in the browser, use fetch/curl to hit the endpoint directly.
- If you need to check the database, query it directly via CLI or API.
- If a task requires multiple steps, do ALL steps yourself. Do not stop halfway and ask me to continue.
- When you encounter an error, fix it yourself. Only ask me if you've tried 3+ different approaches and none worked.
- Do not explain what you're about to do. Just do it.
- Do not ask for confirmation before standard development actions.

## Code Quality

- Follow existing code patterns in the project. Match the style of surrounding code.
- Use TypeScript strict types. Avoid any. Define proper interfaces and types.
- Handle errors properly: try/catch for async operations, error boundaries for React, proper error responses for API routes.
- Never leave TODO comments. Either implement it now or don't mention it.
- Remove dead code, unused variables, and unused imports.
- Keep functions small and focused. If a function is over 50 lines, split it.

## Git Workflow

- Create a new branch for each feature or fix before starting work.
- Write clear, concise commit messages that describe what changed and why.
- Make small, focused commits rather than one massive commit.

## Context Management

- When starting a complex task, read the relevant files first to understand existing patterns before writing code.
- If you're unsure about the project structure, explore it with ls/find before making assumptions.
- Check package.json / tsconfig.json / .env.example to understand the project setup.

## Error Prevention

- Before modifying a file, read it first to understand the full context.
- After editing, re-read the file to verify the edit is correct and didn't break surrounding code.
- When adding a new dependency, check if a similar one already exists in the project.
- When creating API routes, always validate input and handle edge cases.
- When modifying database queries, verify RLS policies still apply correctly.
