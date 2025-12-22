#BuscaCEP
Uma aplicação Full Stack moderna para consulta de endereços. 
O diferencial deste projeto é a implementação de um Backend Middleman, 
que centraliza as regras de negócio e a comunicação com serviços externos, 
garantindo maior segurança e controle sobre os dados.

#Sobre o Projeto
O BuscaCEP foi desenvolvido para consolidar conhecimentos em arquitetura cliente-servidor. 
Diferente de aplicações simples que consultam APIs diretamente do navegador, 
este projeto utiliza o backend como uma ponte de comunicação (Proxy), 
permitindo validações customizadas antes de entregar o dado ao usuário final.

#Arquitetura do Sistema
O fluxo de dados foi projetado para seguir as melhores práticas de desenvolvimento:

1-Client (Frontend): Capta o input do usuário e faz o tratamento visual.
2-Server (Backend): Recebe o CEP, valida o formato e faz a requisição à API externa.
3-ViaCEP (External API): Fornece os dados brutos do endereço.
4-Processamento: O backend formata a resposta e a envia de volta ao Frontend.

#Demonstração
