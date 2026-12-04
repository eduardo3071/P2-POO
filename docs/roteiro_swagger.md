# Roteiro da demonstração no Swagger (4 min)

Apresentador: Eduardo França · Issue #12

Objetivo: mostrar a API funcionando no Swagger (`/docs`): criar um registro, provocar erros 404 e 409, rodar o cálculo de chamados fora do prazo e provar que os dados persistem depois de reiniciar o servidor.

## Antes de começar

1. `pip install -r requirements.txt`
2. `uvicorn main:app --reload`
3. Abrir http://127.0.0.1:8000/docs no navegador.

Dados de exemplo já carregados: 5 solicitantes, 3 técnicos e 9 chamados (app/data/*.json).

## Passo a passo

### 1. Visão geral (≈30 s)

- Mostrar os dois grupos de rotas: **Chamados** e **Pessoas**.
- `GET /chamados` → Try it out → Execute → **200** com a lista.
- Repetir com `tipo=rede` para mostrar o filtro. Com `tipo=impressora` → **422** (tipo inválido).

### 2. Criar um registro (≈45 s)

`POST /chamados` com o corpo:

```json
{
  "tipo": "hardware",
  "titulo": "Mouse quebrado no lab 4",
  "descricao": "Máquina 07 do lab 4 com o mouse sem resposta.",
  "solicitante_id": 3,
  "tecnico_id": 2
}
```

- Resposta **201** com o chamado criado. **Anotar o `id`** retornado (esperado: 10).
- Comentar: o tipo `hardware` cria um objeto da classe `Hardware` (filha de `Chamado`), com SLA de 48 h (RN01, polimorfismo em `prazo_sla()`).

### 3. Provocar 404 – não encontrado (≈30 s)

- `GET /chamados/999` → **404** com `detail`: "Chamado 999 não encontrado."
- Explicar: o controller lança `NaoEncontradoErro` e `routes/erros.py` traduz para HTTP 404.

### 4. Provocar 409 – conflito (≈45 s)

- `POST /chamados/1/fechar` com `{"solucao": "teste"}` → **409**: o chamado 1 já está fechado (RN04).
- Extra, se sobrar tempo: `POST /solicitantes` com `{"nome": "Ana", "email": "ana.souza@campus.edu"}` → **409**, e-mail duplicado (RN06).
- Explicar: `ConflitoErro` → 409.

### 5. Cálculo: chamados fora do prazo (≈30 s)

- `GET /chamados/fora-do-prazo` → **200** com `total` e a lista.
- Explicar: cada tipo tem seu SLA (Hardware 48 h, Software 24 h, Rede 8 h) e o chamado decide sozinho se estourou o prazo.

### 6. Persistência: reiniciar o servidor (≈60 s)

1. No terminal, `Ctrl + C` para parar o uvicorn.
2. Rodar `uvicorn main:app --reload` de novo.
3. Atualizar o Swagger e executar `GET /chamados/{id}` com o id anotado no passo 2 → **200**: o chamado continua lá.
4. Explicar: o `RepositorioJson` grava em `app/data/chamados.json`, então os dados não se perdem ao reiniciar.

## Depois da apresentação

A demonstração altera `app/data/chamados.json`. Para voltar aos dados originais:

```
git checkout -- app/data/
```
