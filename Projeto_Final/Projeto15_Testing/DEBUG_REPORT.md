# Relatório de Depuração - Exemplo

Problema: O LED não acendia mesmo com o sensor coberto.

Observações iniciais:
- Firmware carregado: `controller.ino` (versão inicial)
- Ambiente: Arduino Uno, LDR em A0, LED no pino 13

Passos de depuração:
1. Conectei o Arduino ao Monitor Serial e observei os valores de `analogRead`.
2. Notei que os valores lidos em ambiente claro eram ~900 e ao cobrir chegavam a ~400.
3. O limiar estava originalmente em `300`, por isso não atingia o limiar.

Solução:
- Ajustei `threshold` de `300` para `450` e o LED passou a funcionar como esperado.

Conclusão:
- Usar o Monitor Serial foi a técnica chave para identificar a faixa real do sensor e escolher o limiar correto.
