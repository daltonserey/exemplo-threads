# Pra entender threads

Este é um exemplo que eu usava para ensinar como threads são
usadas em nível de programação.

## Como usar

1. Comece EXECUTANDO o programa `jogo-com-threads.py` (apenas o
   COM threads funciona, na verdade).

2. Em seguida, leia o programa `jogo-sem-threads.py` (leia o
   **SEM** threads). A ideia é que você entenda as duas funções
   do programa: a `main` implementa a interface e a lógica do
   mini-jogo de adivinhação de um número.

3. Reflita sobre o motivo pelo qual o `jogo-sem-threads.py` não
   tem como funcionar, apesar da clareza das duas funções. O
   motivo, é claro, é que os dois loops precisam operar de forma
   concorrente!

4. Agora leia o programa `jogo-com-threads.py`, comparando-o com
   o sem threads. Você deve perceber a simplicidade com que threads
   resolvem o problema.
