
<<<<<<< HEAD
# %%

import scipy.stats as stats
=======

# %% 


import scipy.stats as stats


# %%


>>>>>>> feat/stats-alt
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels as statsmodels
<<<<<<< HEAD
from scipy.stats import chi2_contingency, shapiro
=======
from scipy.stats import chi2_contingency
>>>>>>> feat/stats-alt
from statsmodels.stats.contingency_tables import mcnemar
from statsmodels.formula.api import ols
from statsmodels.stats.anova import anova_lm

<<<<<<< HEAD

# %%


# criando o objeto x que é nossa variável aleatória gerada conforme uma distribuição normal com 1 mil obervações
x = np.random.normal(size=1000) 
x

# %% 

# criando um objetivo novo W que é uma variável aleatória gerada pela distribuição uniforme com 2 mil e 300 obervações
W =  np.random.uniform(size=2300)
W

=======
# %%


x = np.random.normal(size=1000) 

# %%

W =  np.random.uniform(size=2300)
>>>>>>> feat/stats-alt

# %%

# como o n é maior que 30, pode optar pelo teste KS
# H0: amostra provém de uma população normal
# H1: amostra nao provém de uma população normal
<<<<<<< HEAD

res = stats.kstest(x, 'norm')
stat = res.statistic.item()
pval = res.pvalue.item()


# %%

res_shapiro = stats.shapiro(x)
pval_shapiro = res_shapiro.pvalue



print(f'Teste de Normalidade - P-valor:  {pval}')
print(f'P-valor (Shapiro): {pval_shapiro}')

# %%


# é sempre interessante aproveitar e dar uma olhadinha também a fim de observar a normalidade (neste caso bem visível):
plt.hist(x)

# %%

# TESTE DE HOMOGENEIDADE DA VARIANCIA

pesos = pd.read_excel("dados/vacas.xlsx")
pesos
# %%


# MÉDIAS DAS JOVENS
VacaJovem = pesos[pesos['faixa'] == 'jovem']['peso']
VacaJovem
plt.hist(VacaJovem)
estatistica, p_valor_joven = shapiro(VacaJovem)



# %%

# MÉDIAS DAS ADULTAS
VacaAdulta = pesos[pesos['faixa'] == 'adulto']['peso']
VacaAdulta
plt.hist(VacaAdulta)
estatistica, p_valor_adulto = shapiro(VacaAdulta)




# %%

# VERIFICAR A NORMALIDADE DAS AMOSTRAS
print(f"p-value: {p_valor_joven}")
print(f"p-value: {p_valor_adulto}")



# %%


stats.levene(VacaJovem,VacaAdulta)
# trazendo algo visual para confortar:
sns.boxplot(x=pesos["faixa"], y=pesos["peso"], palette="Set2")



# %%


# TESTE t PARA UMA AMOSTRA

gerando = np.random.normal(18, 4, size=1000) 
gerando
media = gerando.mean() 
desvio = gerando.std()
print(f'Média: {media}, Desvio Padrão: {desvio}')


# %% 

# H0: mi = 10
# H1: mi != 10

stats.ttest_1samp(gerando,10)


# %%


# H0: mi = 10
# H1: mi < 10

stats.ttest_1samp(gerando,10, alternative='less') 


# %%


# TESTE t PARA DUAS AMOSTRAS INDEPENDENTES


mc = pd.read_excel("dados/mc_donalds.xlsx")
mc

# VERIFICANDO A NORMALIDADE DAS AMOSTRAS

peso_FL = stats.shapiro(mc["peso"][mc['local']=='FL'])
peso_JK = stats.shapiro(mc["peso"][mc['local']=='JK'])

print(f'P-valor FL: {peso_FL.pvalue}')
print(f'P-valor JK: {peso_JK.pvalue}')


# %%
# VERIFICANDO A HOMOGENEIDADE DAS VARIÂNCIAS
stat = stats.levene(mc["peso"][mc['local']=='FL'] , mc["peso"][mc['local']=='JK'])
stat








# %%

# TESTE DE WELCH
stats.ttest_ind(mc["peso"][mc['local']=='FL'], mc["peso"][mc['local']=='JK'], equal_var=False)



# %%
# Vamos verificar as médias?
jk=mc["peso"][mc['local']=='JK'].mean()
fl=mc["peso"][mc['local']=='FL'].mean()
print(jk,fl)

# %%


# ANOVA - 1 FATOR
# Importando o arquivo
anova1 = pd.read_excel("dados/ANOVA_1fator.xlsx")
anova1

# %%


gasto_jovem = anova1[anova1['Perfil_idade'] == 'Jovem']['Gasto']
gasto_adulto = anova1[anova1['Perfil_idade'] == 'Adulto']['Gasto']
gasto_idoso = anova1[anova1['Perfil_idade'] == 'Idoso']['Gasto']

shapiro_jovem = stats.shapiro(gasto_jovem)
shapiro_adulto = stats.shapiro(gasto_adulto)
shapiro_idoso = stats.shapiro(gasto_idoso)


print(f'P-valor Jovem: {shapiro_jovem.pvalue}')
print(f'P-valor Adulto: {shapiro_adulto.pvalue}')
print(f'P-valor Idoso: {shapiro_idoso.pvalue}')


# %% 


# Para fazer o teste anovo, apenas:
# H0: mu_A = mu_B = mu_C = mu_D
# H1: pelo menos um é diferente
stats.f_oneway(anova1["Gasto"][anova1["Perfil_idade"]=="Jovem"], 
               anova1["Gasto"][anova1["Perfil_idade"]=="Adulto"], 
               anova1["Gasto"][anova1["Perfil_idade"]=="Idoso"])


=======
stats.kstest(x,'norm')
# note que pelo p-valor não rejeito H0, ou seja, meus dados seguem uma normal
>>>>>>> feat/stats-alt


# %%
