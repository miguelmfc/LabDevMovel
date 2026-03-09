# Bloco de Reflexão – Laboratório 5

## 1. 

Na minha opinião, a transparência de concorrência é uma das mais difíceis de implementar corretamente. Pelo laboratório vi que quando dois processos acessam o mesmo recurso ao mesmo tempo podem ocorrer race conditions e que pode criar resultados errados, como aconteceu na tarefa de concorrência com o saldo sendo alterado por dois processos. Em sistemas distribuídos isso é complexo porque os processos rodam em máquinas diferentes.

---

## 2. 

Em jogo como o League of Legends existem vários servidores distribuídos em diferentes regiões do mundo e se o sistema escondesse completamente isso, o jogador não teria como saber em qual servidor está conectado ou por que está com latência alta e instabilidade. No League of Legends, se escolhe em qual região está jogando, o que ajuda a entender problemas de conexão ou ping. 

---

## 3. 

O conceito de async/await permite executar operações que demoram sem bloquear o resto do programa. Isso mostra que nem sempre é possível esconder completamente certos comportamentos do sistema e as vezes precisamos lidar explicitamente com latência ou com operações assíncronas. Na tarefa 7 acontece algo parecido, porque a aplicação precisa lidar de forma consciente com aspectos da distribuição. 

---

## 4. 

O Python possui o GIL, que permite que apenas uma thread execute código Python por vez dentro do interpretador. Isso significa que mesmo usando várias threads, elas acabam executando de forma em sequência em muitas situações e  usar threading poderia nublar uma race condition. O multiprocessing resolve isso criando processos separados, cada um com seu próprio interpretador Python. 

---

## 5. 

O exercício que achei mais interessante foi o da tarefa de concorrência com a simulação de transferências de dinheiro. Sem nenhum controle de concorrência, o resultado final podia ficar incorreto por causa da race condition. Depois foi implementado um mecanismo de lock usando Redis para garantir que apenas um processo modificasse o saldo por vez. Achei interessante porque mostra de forma prática um problema real que pode acontecer em sistemas distribuídos.


