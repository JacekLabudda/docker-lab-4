# Docker – Python + MySQL (sieci i kontenery)

Repozytorium demonstracyjne do zajęć:

**Docker i konteneryzacja - od podstaw do środowisk produkcyjnych**

Celem projektu jest pokazanie jak uruchomić kilka kontenerów w jednej sieci Docker, używając zmiennych środowiskowych i testować komunikację między nimi.

---

## Co znajduje się w repozytorium

```text
.
└── app
   └──  app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
└── README.md
```
- app.py – prosty backend Python/Flask udostępniający endpointy REST
- requirements.txt – zależności Pythona
- Dockerfile – budowanie obrazu backendu
- README.md – instrukcje uruchomienia i testów

## Czego uczy ten przykład
- jak tworzyć i uruchamiać kontenery Dockera
- czym jest sieć Docker (`bridge`) i jak łączyć kontenery
- jak używać zmiennych środowiskowych w kontenerach
- jak testować komunikację backend ↔ baza (`ping`, `nc`)
- jak debugować kontenery poprzez logi

## Backend – Python + Flask
Backend to prosta aplikacja Flask:
- `/` – testowy endpoint zwracający "Backend działa!"
- `/db-test` – wykonuje test połączenia z bazą MySQL

Backend łączy się z bazą przy użyciu zmiennych środowiskowych:
- `MYSQL_HOST` – nazwa kontenera z bazą (`db`)
- `MYSQL_USER` – użytkownik bazy
- `MYSQL_PASSWORD` – hasło użytkownika bazy **(docelowo hasło powinno być sekretem)**
- `MYSQL_DATABASE` – nazwa bazy

## Jak uruchomić
### 1️⃣ Utwórz sieć Docker:
```shell
  docker network create app-network
```
### 2️⃣ Uruchom bazę MySQL
```shell
  docker run -dit --name db \
    --network app-network \
    -e MYSQL_ROOT_PASSWORD=secretpassword \
    -e MYSQL_DATABASE=testdb \
    mysql:latest
```
### 3️⃣ Zbuduj obraz backendu
```shell
  docker build -t backend .
```
### 4️⃣ Uruchom backend
```shell
  docker run -dit --name backend \
    --network app-network \
    -e MYSQL_HOST=db \
    -e MYSQL_USER=root \
    -e MYSQL_PASSWORD=secretpassword \
    -e MYSQL_DATABASE=testdb \
    -p 5555:5000 \
    backend
```
## Testowanie komunikacji

- Logi backendu:
```shell
  docker logs -f backend
```
- Endpointy API:
```shell
  curl http://localhost:5555/
```
```shell
  curl http://localhost:5555/db-test
```
- Test połączenia kontener ↔ kontener:
```shell
  docker exec -it backend ping db
```
```shell
  docker exec -it backend nc -zv db 3306
```
## Zatrzymanie i usunięcie kontenerów
```shell
  docker stop backend db
```
```shell
  docker rm backend db
```
```shell
  docker network rm app-network
```

## Uwagi
- Zmienna `MYSQL_HOST` w backendzie powinna wskazywać nazwę kontenera bazy (`db`)
- Zmienna `MYSQL_PASSWORD` dla bezpieczeństwa powinna być sekretem. Więcej na ten temat w [module 6 - "Bezpieczeństwo kontenerów"](https://github.com/JacekLabudda/docker-lab-6).
- Sieć `app-network` umożliwia kontenerom komunikację między sobą
- Możesz eksperymentować z różnymi portami i zmiennymi środowiskowymi