# Reconstrução em ambiente de teste

Este guia é uma proposta, não um registro histórico de configuração.

1. Acesse https://tally.so/ com a conta usada no curso; procure o formulário original. Se não existir, crie um formulário de teste com os campos descritos no modelo.
2. Acesse https://airtable.com/; procure a base original. Se necessário, crie uma nova base de laboratório e uma tabela de chamados.
3. Acesse https://cloud.activepieces.com/; verifique o workspace, fluxos publicados e o histórico de execuções. Preserve a exportação original, se disponível, em ambiente privado.
4. Em um fluxo de teste, configure uma integração disponível para receber a submissão Tally. Mapeie os campos para uma ação de criação de registro Airtable.
5. Configure uma ação Gmail após a confirmação de criação do registro. Use conta e destinatário de teste, sem envio a terceiros.
6. Submeta um formulário fictício e confira a execução, o registro e a mensagem. Registre os resultados no plano de testes.
7. Antes de publicar, remova dados pessoais, tokens, URLs privadas e identificadores sensíveis de todos os arquivos.

As interfaces e opções dos serviços podem mudar. Confirme os conectores disponíveis na sua conta antes de configurar. Não publique nem altere o fluxo original durante o levantamento.
