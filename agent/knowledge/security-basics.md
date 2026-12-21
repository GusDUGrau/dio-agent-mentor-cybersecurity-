# Fundamentos de segurança

## Conceitos

- **Ativo:** o que tem valor e precisa de proteção (dados, sistema, conta, serviço).
- **Vulnerabilidade:** uma fraqueza. Ex.: uma porta sem tranca.
- **Ameaça:** quem ou o que pode aproveitar a fraqueza. Ex.: um invasor, um malware, um erro humano.
- **Risco:** a chance de a ameaça explorar a vulnerabilidade, combinada com o estrago que isso causaria.
- **Controle:** o que reduz o risco (prevenir, detectar ou recuperar).

Vulnerabilidade sem exposição pode ser risco baixo. Por isso o contexto muda a resposta.

## Tríade CID

- **Confidencialidade:** só quem pode ver, vê.
- **Integridade:** o dado não é alterado sem autorização.
- **Disponibilidade:** o sistema funciona quando é preciso.

## Matriz de severidade

| Impacto \ Probabilidade | Baixa | Média | Alta |
|---|---|---|---|
| **Alto** | Média | Alta | Crítica |
| **Médio** | Baixa | Média | Alta |
| **Baixo** | Baixa | Baixa | Média |

- **Impacto:** Alto se expõe ou altera dados sensíveis, dá controle do sistema ou derruba o serviço. Médio se o dano é parcial ou contornável. Baixo se quase não há dano.
- **Probabilidade:** Alta se está acessível a muitos e é fácil de explorar. Média se exige alguma condição (login, rede interna). Baixa se exige acesso difícil ou várias condições juntas.

É uma matriz didática e simples. No mercado há outros métodos, como o CVSS.

## Referências para conferir

- MITRE ATT&CK (táticas e técnicas de ataque): https://attack.mitre.org
- CWE (tipos de fraqueza em software): https://cwe.mitre.org
- OWASP Top 10 (riscos em aplicações web): https://owasp.org/Top10/

## Boas práticas

- **Menor privilégio:** cada conta e serviço só com o que precisa.
- **Defesa em profundidade:** várias camadas, para uma falha não derrubar tudo.
- **Reduzir a superfície de ataque:** desligar o que não é usado.
- **Nunca confiar na entrada:** validar no servidor e separar dados de comandos.
- **Segredos fora do código** e senhas guardadas com hash próprio para senhas.
- **Autenticação forte:** MFA e, em servidores, chaves em vez de senha.
- **Atualizar, registrar e monitorar.**
- **Backup testado:** só conta se a restauração funciona.
