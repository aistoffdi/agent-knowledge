# Деплой на сервер

Сервер: homeserver `192.168.0.31` (root), Ubuntu 24.04, nginx + systemd. Целевая схема для
любого сервиса. (VPS `92.51.23.55` удалён 11.10.2026; удалённая площадка — нидерландский
`178.253.23.102`.)

## Поток

1. Код в git (GitHub, ветка/PR) — на сервере никогда не «правлю руками»
2. На сервере: `git clone` (первый раз) → `git pull` (обновления)
3. systemd-юнит → `systemctl enable --now`
4. Проверка: статус, логи, health-эндпоинт

## systemd-юнит (образец)

```ini
[Unit]
Description=My service
After=network-online.target
Wants=network-online.target

[Service]
WorkingDirectory=/opt/my-service
ExecStart=/opt/my-service/venv/bin/python main.py
Restart=always
RestartSec=5
EnvironmentFile=/opt/my-service/.env

[Install]
WantedBy=multi-user.target
```

## Правила

- **venv на сервере** — изолированное окружение на каждый сервис, не глобальный pip
- `.env` на сервере — владелец root, права 600, НЕ в git
- nginx как единая точка входа: домен/путь → сервис, TLS через certbot
- Миграции БД — отдельным шагом ДО рестарта сервиса
- Перед обновлением: `git diff HEAD@{1}` — что именно меняется
- Откат: `git checkout <предыдущий коммит>` + рестарт — всегда возможен

## Критерий done

- `systemctl is-active <unit>` = active после 2 минут работы
- Endpoint отвечает 200
- В логах нет свежих traceback
