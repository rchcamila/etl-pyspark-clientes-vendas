#    Questões: 

  ### 1- Qual o motivo fez você escolher a linguagem de programação utilizada para a construção do desafio acima? Alguma vantagem em utilizá-la em detrimento de outra?  
  <span style="color:#FF5733;">Optei por utilizar Python pois o desafio solicitava o uso de PySpark. Essa também é uma linguagem com a qual já possuo familiaridade, o que me permitiu focar mais na lógica e na resolução dos problemas do desafio, ao invés de dificuldades com sintaxe.</span>

***

### 2- Você encontrou algum problema durante a construção do seu código? Se sim, como tentou ou conseguiu solucioná-lo?   
<span style="color:#FF5733;">Sim, encontrei alguns desafios durante o desenvolvimento. Entre eles, esquecimento de importação de bibliotecas, tratamento de encoding para caracteres especiais (como acentuação) e a escrita dos arquivos de saída em ambiente Windows, que exigiu o uso do Pandas como alternativa. Para solucionar esses pontos, utilizei o apoio de ferramentas de IA. </span>

 ***

### 3- Como e onde você documentaria o seu código construído?  
<span style="color:#FF5733;">
Em um projeto pessoal, documentaria o código em um repositório no GitHub, utilizando um README bem estruturado contendo a descrição do projeto, instruções de execução, estrutura dos arquivos e decisões técnicas. Em um ambiente corporativo, além do repositório versionado, a documentação poderia ser compartilhada em ferramentas internas como SharePoint do time, garantindo fácil acesso e padronização. </span>

***

 ### 4- Qual a importância de versionar o código e qual ferramenta você utilizaria para versiona-lo?
  <span style="color:#FF5733;">Versionar o código é fundamental para garantir controle das alterações, histórico de mudanças, colaboração entre desenvolvedores e possibilidade de retorno a versões anteriores em caso de erro. Além disso, permite identificar quem realizou determinada alteração e quando ela ocorreu. A ferramenta que utilizaria para versionamento é o Git, em conjunto com plataformas como GitHub. </span>


***

<span style="color:#FF5733;">Este texto será laranja.</span>

 

### 5- Você utilizou algum pilar de OOP durante a construção do seu código, como herança, encapsulamento ou polimorfismo? Se sim, por que e onde? Se não, por quê? 
 <span style="color:#FF5733;">Neste projeto, não utilizei diretamente pilares clássicos da Programação Orientada a Objetos, como herança ou polimorfismo, pois a proposta do desafio era a construção de um pipeline de ETL funcional e procedural. Optei por uma abordagem modular, separando o código em funções com responsabilidades bem definidas, o que contribui para legibilidade, reutilização e manutenção do código..</span>

***
 

### 6- Em cima do desafio criado, você consegue identificar algum requisito funcional e algum requisito não funcional? Se sim, quais?  

<span style="color:#FF5733;">**Requisitos funcionais:** .</span>

* Ler dados de clientes a partir de um arquivo CSV. 
* Ler e interpretar corretamente um arquivo de vendas em formato posicional. 
* Integrar os dados de clientes e vendas. 
* Gerar resumos de vendas por cliente e por produto. 
* Exportar os resultados em arquivos estruturados. 

<span style="color:#FF5733;">**Requisitos não funcionais:** </span>
* Código organizado, modularizado e de fácil manutenção. 
* Execução local sem necessidade de infraestrutura em nuvem. 
* Clareza na documentação. 
* Facilidade de reprodução do ambiente e dos resultados. 
.</span>

 
***
 

### 7- Como você explicaria sua funcionalidade criada para uma pessoa não familiarizada com programação, por exemplo, alguém do time de negócios? 

<span style="color:#FF5733;">A aplicação foi criada para relacionar dados de clientes com dados de vendas. Antes, essas informações estavam separadas e precisavam ser analisadas manualmente. Com essa solução, os dados passam a ser integrados automaticamente, permitindo visualizar o desempenho de vendas por cliente e por produto, economizando tempo e apoiando a tomada de decisão de forma mais eficiente.  </span>

***

 ### 8- Você utilizou alguma IDE para construir seu código, se sim, qual?  

<span style="color:#FF5733;">Utilizei o Visual Studio Code (VS Code) como ambiente de desenvolvimento. </span>

***
 

### 9- Quais os testes você fez para validar se seu código estava se comportando conforme o esperado e como fez? 

<span style="color:#FF5733;"> Foram implementados testes automatizados utilizando pytest para validar o correto funcionamento do pipeline. Os testes verificam o schema gerado na leitura do arquivo de vendas, garantem que o resumo por cliente seja criado corretamente e validam a regra de negócio do cálculo do ticket médio. Esses testes ajudam a assegurar que o código se comporte conforme o esperado e facilitam futuras manutenções.  </span>

 ***

 
### 10- É comum realizar pesquisas, ler ou relembrar termos esquecidos durante nossos desafios, a fim de conseguirmos resolvê-lo da melhor forma possível e superamos nossos problemas.  Fazemos isso o tempo inteiro! Pode compartilhar conosco qual foi sua experiencia durante esse desafio? Encontrou alguma dificuldade, ou precisou lembrar de algo? Como tentou superar a dificuldade, onde pesquisou, que ferramentas utilizou, para quem perguntou? 

<span style="color:#FF5733;">Apesar de já possuir experiência com Python, este foi meu primeiro desafio com uma proposta completa de ETL utilizando PySpark. Nos primeiros dias, dediquei tempo ao estudo do funcionamento da biblioteca, já que ainda não a havia utilizado anteriormente. Também conversei com amigos com mais experiência na área de dados para validar meu entendimento sobre o desafio. Utilizei cursos da Alura, vídeos no YouTube e ferramentas de IA para superar dificuldades e aprofundar meu aprendizado. A experiência foi muito positiva e motivadora, pois permitiu aplicar conceitos técnicos em um problema prático e estruturado. </span>


 

 