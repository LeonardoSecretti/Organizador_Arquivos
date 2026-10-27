# Organizador de Arquivos

Um organizador simples para manter a pasta **Downloads** mais fácil de navegar. O projeto usa recursos da biblioteca padrão do Python, como `pathlib` e `shutil`, para identificar arquivos e movê-los para pastas por categoria — por exemplo, `Imagens` e `PDFs`.

> **Status:** projeto em desenvolvimento. A detecção de novos arquivos no Windows (ao iniciar, diariamente ou imediatamente) está sendo planejada. O método de execução e os intervalos disponíveis dependem da implementação atual.

## Objetivo

Reduzir a bagunça na pasta Downloads e facilitar a localização dos arquivos, sem precisar organizá-los manualmente um por um.

## Como funciona

1. Define a pasta que será organizada (por padrão, a ideia é usar Downloads).
2. Examina os arquivos e identifica sua categoria.
3. Move cada arquivo para a pasta correspondente.

As categorias citadas até aqui incluem imagens e PDFs. Outras categorias podem ser adicionadas conforme a configuração do projeto.

## Tecnologias

- Python
- `pathlib` — caminhos e arquivos
- `shutil` — movimentação de arquivos

## Requisitos

- Python 3 instalado
- Windows (a automação de inicialização/detecção está direcionada a esse sistema)

## Instalação e execução

Clone o repositório e abra a pasta do projeto:

```bash
git clone <URL_DO_REPOSITORIO>
cd <PASTA_DO_PROJETO>
```

Execute o script principal com Python:

```bash
python <ARQUIVO_PRINCIPAL>.py
```

> Substitua `<URL_DO_REPOSITORIO>`, `<PASTA_DO_PROJETO>` e `<ARQUIVO_PRINCIPAL>` pelos valores do seu repositório. Os nomes dos arquivos e o comando exato não estavam disponíveis no contexto consultado.

## Configuração

Confira no código qual caminho está definido como pasta de origem e quais extensões pertencem a cada categoria. Antes de usar com arquivos importantes, teste com uma pasta contendo cópias.

## Automação no Windows

A intenção do projeto é oferecer detecção no Windows ao iniciar o computador, em uma rotina diária ou imediatamente quando um arquivo novo aparecer. Esses modos só devem ser listados como disponíveis aqui depois de estarem implementados; consulte a versão atual do código para saber o que já funciona.

## Estrutura de pastas de exemplo

```text
Downloads/
├── Imagens/
├── PDFs/
└── Outros/
```

A estrutura final depende das categorias configuradas no projeto.

## Próximos passos

- [ ] Documentar as categorias e extensões reconhecidas
- [ ] Informar o caminho de origem configurável
- [ ] Documentar o modo de execução atual
- [ ] Implementar e documentar os modos de automação para Windows
- [ ] Adicionar exemplos de uso e capturas de tela, se aplicável

## Contribuição

Sugestões e melhorias são bem-vindas. Abra uma issue para discutir uma mudança ou envie um pull request.

## Licença

A licença ainda não foi informada. Adicione um arquivo `LICENSE` antes de declarar termos de uso ou reutilização.
