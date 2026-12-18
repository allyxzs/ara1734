# ARA 1734 — Chamador de Jogadas de Futebol Americano

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1734 logo">

> Descida, distância, decisão — pense como a lateral.

## O que faz

Laboratório de intuição de descida e distância — local e privado, sem dica de aposta. Calcula: chance de conversão, posição de campo, urgência do relógio, tendência ao passe — mais um índice geral, uma recomendação e um cardápio de jogadas/notas.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demo (offline, determinística)

```console
$ ./bin/ara1734 demo
Chamador de Jogadas de Futebol Americano
Chance de conversão: 63%
Posição de campo: 68
Urgência do relógio: 47
Tendência ao passe: 63%
Índice: 68.7/100
Recomendação: Chamada equilibrada — o play-action mantém as duas portas abertas
```

## Como rodar

```console
./bin/ara1734 serve        # http://127.0.0.1:17340
./bin/ara1734 call exemplo/down.json
./bin/ara1734 grafico assets/grafico.svg
./bin/ara1734 demo --lang pt
make check
```

Só local: o servidor escuta em `127.0.0.1:17340`. Sem chamadas de rede, sem telemetria, sem dependências — só a biblioteca padrão de Python. A interface web é totalmente trilíngue (seletor EN/PT/ES, preferência salva no navegador, inglês por padrão).

## API

`GET /api/health` → `{"ok":true,"agente":"ara1734","porta":17340}` · `GET /api/demo` · `POST /api/call` com o JSON de exemplo.

## Testes

`make check` roda a suíte de testes (incluindo cobertura trilíngue de UI/README), regenera o gráfico e compara byte a byte, e executa a demo mais o comando principal no exemplo incluído.

## Privacidade

Tudo roda na sua máquina. Seus dados nunca saem de `127.0.0.1`; a única preferência guardada é o idioma da interface no localStorage.

## Limites honestos

Uma heurística de ensino, não uma previsão e nunca dica de aposta. Chamadas reais dependem de pessoal, clima e defesa mostrada. Os dados da demo são fictícios e fixos (data de referência 2026-12-18); os índices são heurísticas transparentes a partir dos dados que você digita, não medições de atletas ou times reais.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
