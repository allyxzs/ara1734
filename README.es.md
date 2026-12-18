# ARA 1734 — Llamador de Jugadas de Fútbol Americano

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1734 logo">

> Down, distancia, decisión — piensa como la banda.

## Qué hace

Laboratorio de intuición de down y distancia — local y privado, sin consejos de apuestas. Calcula: probabilidad de conversión, posición de campo, urgencia del reloj, tendencia al pase — más un índice general, una recomendación y un menú de jugadas/notas.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demo (sin conexión, determinista)

```console
$ ./bin/ara1734 demo
Llamador de Jugadas de Fútbol Americano
Probabilidad de conversión: 63%
Posición de campo: 68
Urgencia del reloj: 47
Tendencia al pase: 63%
Índice: 68.7/100
Recomendación: Llamada equilibrada — el play-action mantiene ambas puertas abiertas
```

## Cómo ejecutarlo

```console
./bin/ara1734 serve        # http://127.0.0.1:17340
./bin/ara1734 call exemplo/down.json
./bin/ara1734 grafico assets/grafico.svg
./bin/ara1734 demo --lang es
make check
```

Solo local: el servidor escucha en `127.0.0.1:17340`. Sin llamadas de red, sin telemetría, sin dependencias — solo la biblioteca estándar de Python. La interfaz web es totalmente trilingüe (selector EN/PT/ES, preferencia guardada en el navegador, inglés por defecto).

## API

`GET /api/health` → `{"ok":true,"agente":"ara1734","porta":17340}` · `GET /api/demo` · `POST /api/call` con el JSON de ejemplo.

## Pruebas

`make check` ejecuta la suite de pruebas (incluida la cobertura trilingüe de UI/README), regenera el gráfico y lo compara byte a byte, y ejecuta la demo más el comando principal con el ejemplo incluido.

## Privacidad

Todo corre en tu máquina. Tus datos nunca salen de `127.0.0.1`; la única preferencia guardada es el idioma de la interfaz en localStorage.

## Límites honestos

Una heurística de enseñanza, no una predicción y nunca consejo de apuestas. Las llamadas reales dependen del personal, el clima y la defensa mostrada. Los datos de la demo son ficticios y fijos (fecha de referencia 2026-12-18); los índices son heurísticas transparentes a partir de los datos que escribes, no mediciones de atletas o equipos reales.

## Licencia

MIT — Copyright (c) 2026 allyxzs. Ver [LICENSE](LICENSE).
