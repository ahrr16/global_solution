Global Solution - 1º SEMESTRE 

Arthur Henrique Ruiz Ramos – RM568738 

Murillo Gomes de Almeida – RM572196 

DESCRIÇÃO DO PROJETO: 

Este projeto consiste em uma aplicação de sistema inteligente dentro do 
contexto de uma missão espacial, tratando dos módulos com monitoramento de 
dados e utilização de previsões para identificarmos situações estáveis e/ou anormais

ESTRUTURAS DE DADOS: 

- Para o desenvolvimento deste projeto, foram utilizados: - - - - - - - - 
- Biblioteca importada; 
- Sistema de colunas contendo as variáveis utilizadas para a missão; 
- Dicionário (tabela hash); 
- Sistema de fila; 
- Sistema de pilha; 
- Sistema de Lista em série; 
- Estruturas condicionais; 
- Previsão através da regressão linear.

  REGRAS LÓGICAS UTILIZADAS:

  Para a tomada de decisão perante as situações dentro do projeto, o sistema 
booleano foi essencial para determinar se as variáveis dentro da missão espacial 
estavam em conformidade, tendo em vista que, se houvesse algum valor que não 
estivesse de acordo com a condição, haveria um alerta notificando o status do 
módulo em situação divergente com o exigido.

# Sistema de avisos para cada tempo 

<img width="768" height="652" alt="image" src="https://github.com/user-attachments/assets/a017447d-0f68-4768-89d8-e4fca77684a7" />

  print(status_reserva, status_geracao, status_consumo) 
  if status_reserva > status_geracao > status_consumo: 
    print('Manter consumo') 
  elif status_reserva <= status_geracao <= status_consumo or status_geracao <= status_consumo: 
    print('Reduzir consumo!') 
  else: 
    print('-----Falha na leitura----- \n-----Procurar problemas na estrutura energética------') 

  TÉCNICA DE PREVISÃO: 

  Para obtermos um resultado capaz de prever relações entre módulos relacionadas, 
utilizamos o método de regressão linear, já que esta ferramenta é capaz de mensurar 
as variáveis em função a outra, observando seus comportamentos. 

<img width="803" height="585" alt="image" src="https://github.com/user-attachments/assets/7d040bf1-577e-4e14-977a-25195578eb72" />

COMO EXECUTAR: 

  ACESSO AO PROJETO:
  É possível acessar o código fonte do projeto inicial ou baixá-lo. 
    PRÉ-REQUISITOS:
    - Possuir o pacote Python 3.10 ou superior (Para a execução do programa, 
    recomenda-se o Google Collab); 
    - Faça a instalação dos diretórios necessários:  
  Pandas, numpy, matplotlib e scikit-learn; 
  
  FUNCIONALIDADE DO PROGRAMA – EXEMPLO DE ENTRADA/SAÍDA:
  Podemos utilizar o sistema booleano como exemplo de entrada e saída do 
programa presente no projeto 

ENTRADA: 
<img width="726" height="213" alt="image" src="https://github.com/user-attachments/assets/948adc77-142d-4567-b129-5597e478cc48" />

SAíDA:  

Para os módulos funcionando em conformidade – 1= verdadeiro, ligado: 
Módulos funcionando corretamente  
Para a situação inconsistente do módulo - 0 = falso, desligado: 
ALERTA! Um ou mais módulos desligaram 

LINK DO VÍDEO: https://youtu.be/JhUtyTGV2S0
