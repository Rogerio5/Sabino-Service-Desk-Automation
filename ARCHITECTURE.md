# Arquitetura lógica

A cadeia registrada no currículo de outubro de 2026 é Tally → Activepieces → Airtable → Gmail.

```mermaid
sequenceDiagram
  actor S as Solicitante
  participant T as Tally
  participant A as Activepieces
  participant B as Airtable
  participant G as Gmail
  S->>T: Enviar solicitação
  T->>A: Acionar automação
  A->>B: Registrar chamado
  B-->>A: Resultado do registro
  A->>G: Solicitar envio de confirmação
  G-->>S: E-mail de confirmação
```

A sequência detalha responsabilidades lógicas. A tela do Activepieces confirma o gatilho Nova Submissão do Tally, a ação Criar Registro do Airtable e Enviar e-mail do Gmail na versão #1. O mecanismo de autenticação, mapeamento de campos e configurações de erro não foram recuperados. A solução de reconstrução deverá confirmar esses itens.

Não há evidência de AWS como hospedagem ou componente deste fluxo. Não confundir com outros trabalhos da formação.
