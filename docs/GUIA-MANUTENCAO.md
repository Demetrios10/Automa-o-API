# Guia de manutenção e qualidade

## Responsabilidades e arquitetura

`clients/` concentra rotas e verbos REST; `tests/conftest.py` configura e encerra o contexto de requisição; `tests/test_posts_client.py` verifica o cliente com mocks; `tests/test_posts_api.py` valida o contrato real.

## Verificação antes de enviar alterações

Execute na raiz do projeto, em um ambiente isolado. Consulte o README para a instalação e a suíte completa.

```bash
python -m pip install -r requirements.txt
python -m pytest -q tests/test_posts_client.py
```

A execução rápida não substitui os testes de integração/E2E definidos nos workflows. Confira o resultado e os artefatos da revisão no GitHub Actions.

## Riscos específicos

JSONPlaceholder simula escritas e não garante persistência. Asserções de contrato e regras ficam nos testes; mantenha o cliente responsável somente pelo transporte.

## Checklist de revisão

- [ ] Nomes claros e funções com uma responsabilidade; preservar contratos públicos e a arquitetura existente.
- [ ] Cobrir o comportamento alterado com testes determinísticos, incluindo caso negativo ou de fronteira quando aplicável.
- [ ] Evitar código duplicado, dependências desnecessárias e dados sensíveis em código, logs ou relatórios.
- [ ] Atualizar configuração/documentação quando a execução mudar; preservar evidências históricas.
- [ ] Revisar o diff e verificar todos os checks aplicáveis antes do merge. Não tratar validação parcial como aprovação da suíte completa.
