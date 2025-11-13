# Projeto 15 - Plano de Teste e Relatório de Depuração

Este documento contém casos de teste recomendados para validar os Projetos 13 e 14.

Tabela de Casos de Teste (exemplo para Projeto14 - Arduino)

| ID | Ação | Resultado Esperado | Resultado Obtido |
| --- | --- | --- | --- |
| T-01 | Ligar o sistema em ambiente claro | LED permanece desligado | (Passou/Falhou) |
| T-02 | Cobrir totalmente o LDR | LED acende em < 1s | (Passou/Falhou) |
| T-03 | Cobrir parcialmente o LDR | LED permanece desligado (teste de limiar) | (Passou/Falhou) |
| T-04 | Reiniciar sistema com sensor desconectado (Pi) | Web app apresenta valores simulados ou erro controlado | (Passou/Falhou) |
| T-05 | Acessar página web do Pi na rede Wi-Fi | Página HTML carrega e atualiza valores | (Passou/Falhou) |

Procedimento de execução dos testes:
- Documente data, hora, versão do firmware/soft e observações.
- Para cada caso, faça 3 execuções e registre tempos de resposta e resultados.
