# FIAP - Faculdade de Informática e Administração Paulista

<p align="center">
<a href= "https://www.fiap.com.br/"><img src="assets/logo-fiap.png" alt="FIAP - Faculdade de Informática e Admnistração Paulista" border="0" width=40% height=40%></a>
</p>

<br>

# Enterprise Challenge - Sprint 4 - Reply

## Energy Dash

## 👨‍🎓 Integrantes: 
- <a href="www.linkedin.com/in/vinicius-santana-97a9b54a">Vinícius Pereira Santana 1</a>
- <a href="https://www.linkedin.com/company/inova-fusca">Vitor Augusto Prado Guisso 2</a>
- <a href="https://www.linkedin.com/company/inova-fusca">Ryan Carlos Sousa Alves da Cunha 3</a> 

## 👩‍🏫 Professores:
### Tutor(a) 
- <a href="https://www.linkedin.com/company/inova-fusca">Lucas Gomes Moreira</a>
### Coordenador(a)
- <a href="https://www.linkedin.com/company/inova-fusca">Andre Godoi Chiovato</a>


## 📜 Descrição

*Este projeto propõe um sistema para solução de monitoramento e previsão de consumo energético com ingestão de ESP32 (simulação), banco relacional e dashboard..*

## 📜 Link do Vídeo

*https://youtu.be/Q8CiVgT9Pdw*

## 📁 Estrutura de pastas

Dentre os arquivos e pastas presentes na raiz do projeto, definem-se:

- <b>.github</b>: Nesta pasta ficarão os arquivos de configuração específicos do GitHub que ajudam a gerenciar e automatizar processos no repositório.

- <b>assets</b>: Aqui estão presentes os arquivos relacionados a imagem desse readme e a pasta prints, contendo a as evidências e realizações de cada requisito proposto em cada etapa e na pasta Prints do Sistema de Gestão - Energy Dash é possível identificar todas as evidências do sistema criado, inclusive o diagrama em diagrama.drawio.

- <b>config</b>: Posicione aqui arquivos de configuração que são usados para definir parâmetros e ajustes do projeto.

- <b>document</b>: Aqui estão a documentação  FIAP - Enterprise Challenge - Sprint 4 - Reply 03_10 e Links (link do vídeo)

- <b>scripts</b>: Aqui estão localizados os arquivos de schema.sql de criação de tabelas, o arquivo load_data.sql para carregamentoa.

- <b>src</b>: Aqui esta localizado a pasta ENERGY DASHBOARD com os arquivos contendo o código fonte do sistema.

- <b>README.md</b>: arquivo que serve como guia e explicação geral sobre o projeto (o mesmo que você está lendo agora).

## 🔧 Requisitos

*

- Python 3.10+
- Flask
- Bibliotecas: matplotlib, pandas, numpy, scikit-learn
- Oracle Data Modeler instalado e configurado
- Oracle SQL Developer
- Conexão com o banco Oracle da FIAP (oracle.fiap.com.br/orcl) // ATENÇÃO: Foi utilizado dados de login e senha de um aluno, altere os dados para o seu caso necessário.

*
## 🔧 Como executar o código

*

1. Certifique-se de que as bibliotecas estejam instaladas.
2. Execute o arquivo run.bat com duplo clique em caso de windows.
3. Execute o arquivo run.sh através do terminal em caso de Linux ou macOS.

#!/bin/bash
cd "$(dirname "$0")"
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py


*


## 🗃 Histórico de lançamentos

* 0.1.0 - 03/10/2025
    * 

## 📋 Licença

<img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/cc.svg?ref=chooser-v1"><img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/by.svg?ref=chooser-v1"><p xmlns:cc="http://creativecommons.org/ns#" xmlns:dct="http://purl.org/dc/terms/"><a property="dct:title" rel="cc:attributionURL" href="https://github.com/agodoi/template">MODELO GIT FIAP</a> por <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://fiap.com.br">Fiap</a> está licenciado sobre <a href="http://creativecommons.org/licenses/by/4.0/?ref=chooser-v1" target="_blank" rel="license noopener noreferrer" style="display:inline-block;">Attribution 4.0 International</a>.</p>


