# Plano de testes proposto

Nenhum dos cenários abaixo foi executado nesta revisão. Resultado histórico declarado não equivale a uma nova homologação.

| ID | Cenário | Resultado esperado | Status |
|---|---|---|---|
| E2E-01 | Envio válido com dados fictícios | Um registro e uma confirmação de e-mail | Pendente |
| VAL-01 | Campo obrigatório ausente | Solicitação rejeitada ou sinalizada | Pendente |
| ERR-01 | Falha de gravação no Airtable em ambiente de teste | Não confirmar sucesso; registrar falha | Pendente |
| ERR-02 | Falha de envio de e-mail em ambiente de teste | Registro preservado e falha identificável | Pendente |
| DUP-01 | Reenvio da mesma submissão | Detectar duplicidade pela referência da submissão, se implementado | Pendente |
| PRIV-01 | Revisão das evidências públicas | Nenhuma credencial ou dado pessoal exposto | Pendente |

## Registro de execução

Para cada teste, registrar ID, data e hora, versão do fluxo, dados sintéticos usados, resultado esperado e observado, status e evidência sanitizada. Somente marcar como aprovado após observar o resultado. Os cenários de erro e deduplicação são melhorias propostas, não funcionalidades confirmadas.
