# Zov

Launcher Python com banner de terminal e utilitários básicos de segurança defensiva executados no próprio dispositivo.

## Compatibilidade

- Python 3.8 ou superior
- Termux, Kali Linux e outras distribuições Linux
- Sem dependências Python adicionais e sem necessidade de root

## Instalação

**Termux**

```sh
pkg update
pkg install python git
git clone https://github.com/magalhaesjv788-gif/Zov.git
cd Zov
python zov.py
```

**Kali Linux, Debian ou Ubuntu**

```sh
sudo apt update
sudo apt install python3 git
git clone https://github.com/magalhaesjv788-gif/Zov.git
cd Zov
python3 zov.py
```

Em outras distribuições, instale Python 3 pelo gerenciador de pacotes da distribuição e execute `python3 zov.py`.

## Ferramentas implementadas

No menu, selecione:

1. **Gerador de senha segura** — gera senha aleatória com o módulo criptográfico padrão do Python e não a salva.
2. **Hash SHA-256 de arquivo** — calcula o hash de um arquivo local, útil para comparar sua integridade com uma referência confiável.
3. **Verificador de permissões** — sinaliza permissões POSIX de gravação por grupo/outros e leitura ampla de alguns nomes de arquivos potencialmente sensíveis.
4. **Configurador de proxy** — valida localmente uma URL HTTP/HTTPS e mostra comandos `export` para a sessão do terminal. Não testa nem contata o proxy, não guarda credenciais e só afeta aplicativos que respeitam essas variáveis.

Digite `help` para listar as opções, ou `0` para sair. Apenas as opções 1–4 estão implementadas; 5–300 são marcadores e ainda não executam ferramentas.

## Escopo e segurança

As ferramentas atuais operam localmente nos arquivos e no terminal do usuário. O projeto não faz varredura de redes, exploração de sistemas, controle de máquinas de terceiros ou instalação automática de ferramentas de terceiros. Não implemente nem use botnets: elas controlam dispositivos sem autorização e podem causar danos. O verificador de permissões é uma checagem simples e não substitui uma auditoria completa.
