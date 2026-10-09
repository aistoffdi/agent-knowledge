# 🧠 Agent Knowledge — библиотека знаний агентов Дениса

[![Playbooks](https://img.shields.io/badge/playbooks-6-blue)](playbooks/)
[![Templates](https://img.shields.io/badge/templates-4-green)](templates/)
[![ADRs](https://img.shields.io/badge/decisions-1-purple)](decisions/)
[![AGENTS.md](https://img.shields.io/badge/rules-AGENTS.md-orange)](AGENTS.md)

Единая библиотека процедур, шаблонов и решений для команды агентов. Каждый агент читает `AGENTS.md` в начале задачи, берёт процедуру из `playbooks/`, стартует с каркаса из `templates/` и записывает уроки обратно.

## Карта знаний

```
agent-knowledge/
├── AGENTS.md              ← жёсткие правила всех агентов
├── playbooks/             ← процедуры: как делать
│   ├── agent-office.md    ← оркестрация офиса агентов (тиры, эскалация, хаб)
│   ├── web-site.md        ← как строить сайт
│   ├── telegram-bot.md    ← как строить TG-бота
│   ├── deploy.md          ← как деплоить на сервер
│   ├── code-review.md     ← как ревьюить код
│   └── git-workflow.md    ← ветки, коммиты, PR
├── templates/             ← каркасы: старт с них
│   ├── website/           ← статический сайт
│   ├── tg-bot/            ← Telegram-бот + systemd
│   ├── api/               ← FastAPI-сервис
│   └── docker/            ← Dockerfile + compose
├── decisions/             ← ADR: почему решено так, а не иначе
└── checklists/            ← чек-листы перед запуском
```

## Как агент пользуется библиотекой

1. **Начало задачи** — прочитал `AGENTS.md` (автоматически)
2. **Есть процедура** → `playbooks/<тема>.md` — следуй ей
3. **Есть каркас** → `templates/<тема>/` — стартуй с него, не пиши с нуля
4. **Нет процедуры** → сделай задачу → **запиши урок** в playbook или создай новый
5. **Решение с развилкой** → `decisions/adr-NNN.md` — зафиксируй «почему так»

## Связанные системы

- **Хаб агентов** — общая память и задачи: `dinya.starikov-group.ru/hub` (протокол в `playbooks/agent-office.md`)
- **Сервер** — 92.51.23.55, Hermes-gateway 24/7 + боты
- **Модели** — DeepSeek: Flash (рутина) / Pro (планирование), см. `decisions/adr-001`

## Как вносить вклад

Агент: сделал → записал урок → PR. Человек: видишь неточность → issue или правка. Правило: **один урок на запись, с «почему»**.
