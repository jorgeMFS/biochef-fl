# Semana 09 (2026-11-28 a 2026-12-04)

## Feito esta semana

- Concluí e enviei o documento sobre a integração da aprendizagem federada no BioChef.
- Fiz o inventário dos três TREs: `oscar`, `flare` e `ariel`.
- Migrei o código da experiência Flower da versão `1.7.0` para a versão `1.45.0`.

## Lido / aprendido

- Aprofundei o conhecimento dos três TREs através do inventário realizado.
- O Flower `1.7.0` não instala no Python 3.13 dos TREs. Por isso e pelo facto de ser uma versão mais recente, podendo ser melhor comparada com a `2.9.1` do NVFlare, uso a versão `1.45.0`.

## Testado / experiências

- Inventário dos TREs (observações preliminares): Python 3.13 do sistema sem pip, sem root, docker sem permissão, 4 CPUs, 7.8 GiB de RAM com cerca de 2 GiB livres. Teste de portas entre dois TREs inconclusivo (SSH acessível, porta de teste com timeout, firewalld ativo).
- Ainda não coloquei os dados ou o código nos TREs, nem executei experiências nesses ambientes.
- Flower local `1.45.0`, 200 rondas, uma seed: melhor ronda 164 (igual ao `1.7.0`); melhor RMSE 428.839187 vs 428.838893 e RMSE final 432.623108 vs 432.622748 (diferenças relativas inferiores a 1e-6). Tempo não medido; ainda sem execução remota.
- Ainda não testei a comunicação entre os TREs e o orquestrador.

## Bloqueado / questões para os orientadores

- Tive inicialmente um erro no perfil necessário para ligar à VPN, pois estava desatualizado. Pedi um novo ao João Marques e o problema ficou resolvido.
- Depois, ocorreu uma falha de autenticação na VPN e não consegui aceder à página da intranet. O acesso voltou a funcionar após algum tempo, mas não consegui confirmar a causa.
- Atualmente consigo ligar-me à VPN (túnel ativo, 6 rotas recebidas, sem erros no cliente) e a rota para os TREs passa pelo túnel, mas a ligação TCP à porta 22 dos três dá timeout. Causa não identificada.
- Impacto: ainda não iniciei a instalação do Flower e do NVFlare nos TREs, que é o próximo passo do plano.

## Plano para a próxima semana

- Assim que o acesso SSH estiver disponível, instalar o Flower `1.45.0` e o NVFlare `2.9.1` nos TREs e colocar os dados e o código nos ambientes correspondentes dos três TREs.
- Executar as experiências nos TREs e continuar a comparação entre Flower e NVFlare com os resultados das execuções remotas.
- Testar a comunicação com o orquestrador.
- Resolver ou acompanhar os problemas de acesso à VPN e aos TREs, recorrendo ao apoio responsável se persistirem.
