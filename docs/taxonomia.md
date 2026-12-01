# Taxonomia

O classificador nao treina. Soma quantas expressoes de cada tipo aparecem no texto ja em minusculas.

| Tipo | Expressoes |
| --- | --- |
| fatura | fatura, factura, nuit, iva |
| recibo | recibo, recebemos |
| contrato | contrato, clausula, partes |
| identificacao | bilhete de identidade, data de nascimento, nacionalidade |

Ganha o tipo com mais pontos. Empate fica com a primeira chave desta tabela, porque `max` percorre o dicionario por ordem de insercao. Zero em todos os tipos devolve `desconhecido`.

O campo `pontos` no resultado mostra a contagem, para se ver porque um texto caiu num tipo.

Datas: `dd/mm/aaaa`, com dia de 1 a 31 e mes de 1 a 12. Nao confirma se o dia existe naquele mes.

Valores: numero com milhares separados por espaco ou ponto, decimal opcional com virgula, seguido de `MT` ou `MZN`.
