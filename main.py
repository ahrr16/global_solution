# Importação do banco de dados telemetria.csv através do pandas
import pandas as pd
df = pd.read_csv('telemetria.csv') # Armazena os dados do arquivo telemetria.csv em um DataFrame

# Os dados que representam o status da missão
print(df.head()[0:0]) 

# Importação das colunas 

data = df['datastamp']
tempo = df['timestamp']
suporte_vida = df['vida_support']
energia = df['energia']
comunicacao = df['comunicacao']
habitat = df['habitat']
laboratorio = df['laboratorio']
armazenamento = df['armazenamento']
geracao_energia = df['geracao_kw']
consumo_energia = df['consumo_kw']
reserva = df['reserva_percent']
temp_interna = df['temp_int_c']
temp_externa = df['temp_ext_c']
radiacao = df['radiacao_msv'].dropna()
qualidade = df['qualidade_comms_percent']
velocidade_vento = df['velocidade_vento_mps']
evento_tipo = df['evento_tipo']
evento_descricao = df['evento_descricao']


# Tabela indicando qual o status dos módulos ao decorrer de um dia simulado salvando em uma lista dentro de um dicionário
status= {
  'Status do Suporte de Vida': None,
  'Status da Energia': None,
  'Status da Reserva': None,
  "Status da Comunicação": None,
  'Status do Habitat': None,
  'Status do Laboratório': None,
  'Status do Armazenamento': None 
}
lista_suporte_status, lista_energia_status, lista_comunicacao_status, lista_habitat_status, lista_laboratorio_status, lista_armazenamento_status = [],[],[],[],[],[]
for data, suporte_status, energia_status, comunicacao_status,habitat_status, laboratorio_status, armazenamento_status in zip(tempo,  suporte_vida, energia,comunicacao,habitat,laboratorio,armazenamento): # Atuliza o dicionário 'status' com os valores simulados dos módulos
  'print(data, suporte_status, energia_status, comunicacao_status,habitat_status, laboratorio_status, armazenamento_status)'
  lista_suporte_status.append(suporte_status)
  lista_energia_status.append(energia_status)
  lista_comunicacao_status.append(comunicacao_status)
  lista_habitat_status.append(habitat_status)
  lista_laboratorio_status.append(laboratorio_status)
  lista_armazenamento_status.append(armazenamento_status)
  status['Status do Suporte de Vida']=lista_suporte_status
  status['Status da Energia'] = lista_energia_status
  status['Status da Reserva'] = lista_comunicacao_status
  status['Status da Comunicação'] = lista_comunicacao_status
  status['Status do Habitat'] = lista_habitat_status
  status['Status do Laboratório'] = lista_laboratorio_status
  status['Status do Armazenamento'] = lista_armazenamento_status


# Lista com séries de dados referentes ao uso dos módulos
lista_geracao, lista_consumo,lista_reserva,lista_tem_int, lista_tem_ext,lista_radiacao,lista_vento, lista_tempo = [],[],[],[],[],[],[],[]


for status_geracao, status_consumo, status_reserva, status_temp_int, status_temp_ext, status_radiacao, status_vento, status_tempo in zip(geracao_energia,consumo_energia,reserva,temp_interna,temp_externa,radiacao,velocidade_vento, tempo): # Atualiza as listas com os novos parâmetros dos dados disponíveis 
  print(status_geracao, status_consumo, status_reserva, status_temp_int, status_temp_ext, status_radiacao, status_vento) 
  lista_geracao.append(status_geracao)
  lista_consumo.append(status_consumo)
  lista_reserva.append(status_reserva)
  lista_tem_int.append(status_temp_int)
  lista_tem_ext.append(status_temp_ext)
  lista_radiacao.append(status_radiacao)
  lista_vento.append(status_vento)
  lista_tempo.append(status_tempo)

# Alertas em ordem de chegada
alertas = []
for evento in evento_tipo:
  alertas.append(evento)

print(alertas)
   
# Previsão da radiação
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

X = np.array(lista_tempo).reshape(-1, 1)
y = np.array(lista_radiacao).reshape(-1, 1)

modelo = LinearRegression()
modelo.fit(X,y)

y_pred = modelo.predict(X)

plt.figure('Radiação vs Tempo')
plt.scatter(X,y, color='blue', label='Observado')
plt.plot(X, y_pred, color='red',label='Ajuste Linear')
plt.xlabel('Tempo')
plt.ylabel('Radiação')
plt.legend()
plt.show()

#Previsão radioativa para novos valores de tempo

novo_tempo = [340, 440, 540, 600]

for tempo_usado in range(0,4):

  previsao =  modelo.intercept_ + modelo.coef_[0]*novo_tempo[tempo_usado]
  if previsao > 0.115:
    print('Radiação chegando em níveis perigosos')

# Pilhas para registros dos últimos eventos analisados

from collections import deque 

registros = deque([])

for registro in evento_descricao.dropna():
  registros.append(registro)
print(registros)

# Sistema de avisos para cada tempo

for a, b,c,d,e,f,g in zip(lista_suporte_status, lista_energia_status, lista_comunicacao_status, lista_habitat_status, lista_laboratorio_status, lista_armazenamento_status, tempo):
  if a ==b==c==d==e==f == 1:
    print( 'Módulos funcionando corretamente')
  elif a != 1:
    print('-----MÓDULO DE VIDA NÃO ESTÁ FUNCIONANDO-----')
  elif  b != 1 or c !=1 or d !=1 or e != 1 or f != 1 or g != 1:
    print('ALERTA! Um ou mais módulos desligaram')


for status_geracao, status_consumo, status_reserva, status_temp_int, status_temp_ext, status_radiacao, status_vento in zip(geracao_energia,consumo_energia,reserva,temp_interna,temp_externa,radiacao,velocidade_vento):
  print(status_reserva, status_geracao, status_consumo)
  if status_reserva > status_geracao > status_consumo:
    print('Manter consumo')
  elif status_reserva <= status_geracao <= status_consumo or  status_geracao <= status_consumo:
    print('Reduzir consumo!')
  else:
    print('-----Falha na leitura----- \n-----Procurar problemas na estrutura energética------') 

