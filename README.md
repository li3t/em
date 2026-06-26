# em readme.md

## Startup
Run command:
```bash
git clone https://github.com/li3t/em.git
cd em
docker compose up -d
```

## Check result
### In terminal
```bash
curl http://SERVER-IP-ADDRESS
```

### In browser
http://SERVER-IP-ADDRESS


## How it works:
The request arrives on port 80, which is forwarded to the container and is being listened to by nginx. Nginx's configuration file describes that any request that arrives on port 80 must be redirected to the server "backend" on port 80 using the http protocol. Based on the data from the Docker DNS server, the nginx container understands the IP-address of "backend" and forwards the request there.


Запрос приходит на порт 80, который  проброшен в контейнер  и прослушивается "nginx". У "nginx" в конфигурационном файле описано, что любой запрос, который приходит на порт 80, должен быть перенаправлен в сторону сервера "backend" на  порт 80 по протоколу "http" . На основании данных от DNS сервера Docker контейнер "nginx" понимает, по какому IP-адресу находится сервер "backend" и перенаправляет запрос туда