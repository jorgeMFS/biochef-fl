# Semana 10 (2026-12-05 a 2026-12-11)

## Feito esta semana

- Obtive acesso SSH aos três TREs: `oscar`, `flare` e `ariel`. O acesso ficou disponível na terça-feira à noite e comecei a trabalhar nos ambientes na quarta-feira.
- Instalei e preparei o Flower e o NVFlare nos três TREs, juntamente com os dados e o código da experiência.
- Executei separadamente o Flower e o NVFlare em cada um dos três TREs.
- Adaptei o código Flower para executar uma experiência distribuída entre os três TREs.
- Na reunião de quinta-feira, foi esclarecida a origem do problema de comunicação entre os TREs e o orquestrador, mas não consegui corrigi-lo até ao final da semana.

## Lido / aprendido

- Comparei os resultados das execuções locais em cada TRE com os resultados anteriores e com os da nova versão do código Flower, preparada para os três TREs e testada num único TRE.
- Os valores obtidos foram muito semelhantes entre as execuções comparadas.

## Testado / experiências

- Corri Flower e NVFlare separadamente em cada um dos três TREs.
- Testei num único TRE a nova versão do código Flower, adaptada para a futura execução distribuída, e comparei os resultados com os anteriores.
- Comecei a executar Flower em simultâneo nos três TREs, mas a comunicação entre os ambientes e o orquestrador não funcionou; a correção ainda está pendente.
- Ainda não executei a experiência distribuída completa com NVFlare nos três TREs.

## Bloqueado / questões para os orientadores

- Como o acesso aos TREs só ficou disponível na terça-feira à noite, comecei o trabalho nos ambientes na quarta-feira.
- A comunicação entre os três TREs e o orquestrador continua a impedir a execução distribuída com Flower. A causa foi identificada e esclarecida na reunião de quinta-feira, mas o problema ainda não estava corrigido no final da semana.

## Plano para a próxima semana

- Corrigir e testar a comunicação entre os três TREs e o orquestrador.
- Executar a experiência Flower distribuída nos três TREs.
- Executar a experiência equivalente com NVFlare nos três TREs.
- Comparar os resultados distribuídos de Flower e NVFlare com as execuções anteriores.
- Continuar a avaliar a comunicação com o orquestrador e os restantes passos de integração no BioChef.
