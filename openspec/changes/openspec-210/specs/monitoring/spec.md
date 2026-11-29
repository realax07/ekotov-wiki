## MODIFIED Requirements

### Requirement: Доступ к дашборду — только учетка owner через nginx

Доступ к `/netdata/` MUST требовать HTTP Basic-аутентификацию на уровне nginx (парная проверка на точной и префиксной локациях) ДО проксирования в netdata (ОВ-2, FR-76). Файл htpasswd MUST храниться вне репозитория и монтироваться в контейнер frontend read-only; пароль basic auth MUST быть отдельным от пароля учетки owner в wiki. Без валидных кредов — 401. Скрытие ссылки в сайдбаре для не-owner MUST NOT являться механизмом защиты — границей доступа является basic auth nginx.

#### Scenario: Owner входит по кредам basic auth

- **GIVEN** htpasswd с кредами owner сгенерирован и смонтирован в frontend
- **WHEN** owner открывает `/netdata/` и вводит креды basic auth
- **THEN** дашборд открывается (200) — повторный ввод не требуется, пока
  браузер держит креды (FR-76)

#### Scenario: Негативный: без кредов доступ закрыт

- **GIVEN** прод-стек поднят, htpasswd смонтирован
- **WHEN** клиент (в т.ч. пользователь PE и неавторизованный) запрашивает
  `/netdata/` без basic-кредов
- **THEN** nginx отвечает 401 ДО любого обращения к netdata (ОВ-2, FR-76)

#### Scenario: Негативный: htpasswd вне репозитория

- **GIVEN** файл htpasswd создан на VPS
- **WHEN** репозиторий инспектируется
- **THEN** файла/хеша в git нет (`.gitignore` покрывает артефакт; FR-76)

#### Scenario: Пароль basic auth отдельный от пароля wiki

- **GIVEN** htpasswd сгенерирован для owner
- **WHEN** креды basic auth сравниваются с паролем учетки owner в wiki
- **THEN** это разные пароли — basic auth использует отдельный секрет (FR-76)

#### Scenario: htpasswd смонтирован read-only

- **GIVEN** прод-стек поднят
- **WHEN** инспектируется монтирование htpasswd в контейнер frontend
- **THEN** файл смонтирован в режиме read-only (FR-76)
