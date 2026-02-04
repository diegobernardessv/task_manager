# 📋 Task Manager - Gerenciador de Tarefas

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![License](https://img.shields.io/badge/License-DBSolutions-green.svg)
![Status](https://img.shields.io/badge/Status-Active-success.svg)

**Um gerenciador de tarefas completo e eficiente desenvolvido em Python**

</div>

---

## 📖 Sobre o Projeto

O **Task Manager** é uma aplicação de linha de comando desenvolvida em Python que permite gerenciar suas tarefas de forma eficiente e organizada. Com uma interface intuitiva, o sistema oferece funcionalidades completas para controle de tarefas diárias, priorizações e prazos.

### ✨ Funcionalidades Principais

- ✅ **Adicionar Tarefas** - Crie novas tarefas com descrição, prioridade e deadline
- 📋 **Visualizar Tarefas** - Liste todas as tarefas, pendentes ou concluídas
- ✏️ **Editar Tarefas** - Modifique a descrição de tarefas existentes
- 🗑️ **Excluir Tarefas** - Remova tarefas com confirmação de segurança
- ✓ **Marcar como Concluída** - Alterne o status entre concluída e pendente
- 🔍 **Buscar Tarefas** - Encontre tarefas específicas por palavras-chave
- 💾 **Persistência de Dados** - Todas as tarefas são salvas automaticamente em JSON
- 🎨 **Interface Amigável** - Menu interativo com ícones e mensagens coloridas

---

## 🚀 Como Usar

### Pré-requisitos

- Python 3.10 ou superior instalado no sistema

### Instalação

1. Clone ou baixe o repositório:
```bash
git clone <url-do-repositorio>
cd "Task Manager"
```

2. Execute o programa:
```bash
python gerenciador_de_tarefas.py
```

### Utilização

Ao iniciar o programa, você verá um menu interativo com as seguintes opções:

```
==================================================
  GERENCIADOR DE TAREFAS - DBSolutions Lab
==================================================
1. Adicionar tarefa
2. Mostrar todas as tarefas
3. Mostrar tarefas pendentes
4. Mostrar tarefas concluídas
5. Editar tarefa
6. Excluir tarefa
7. Marcar como concluída/pendente
8. Buscar tarefa
9. Sair
==================================================
```

#### Exemplos de Uso

**Adicionar uma tarefa:**
```
Escolha uma opção: 1
Descrição da tarefa: Estudar Python
Prioridade (baixa/média/alta) [média]: alta
Deadline (DD/MM/YYYY) [opcional]: 15/02/2026
✓ Tarefa adicionada com sucesso! (Total: 1)
```

**Visualizar tarefas:**
```
Escolha uma opção: 2

📋 TODAS AS TAREFAS (1):
1. [○] 🔴 Estudar Python | 📅 15/02/2026
```

**Marcar como concluída:**
```
Escolha uma opção: 7
Número da tarefa: 1
✓ Tarefa marcada como concluída!
```

---

## 🏗️ Estrutura do Código

O projeto utiliza programação orientada a objetos com as seguintes características:

### Classe `TaskManager`

Classe principal responsável por toda a lógica de gerenciamento de tarefas.

**Métodos principais:**
- `carregar_tarefas()` - Carrega tarefas do arquivo JSON
- `salvar_tarefas()` - Salva tarefas no arquivo JSON
- `adicionar_tarefa()` - Adiciona nova tarefa com validações
- `mostrar_tarefas()` - Exibe tarefas com filtros opcionais
- `editar_tarefa()` - Modifica descrição de uma tarefa
- `excluir_tarefa()` - Remove tarefa com confirmação
- `marcar_concluida()` - Alterna status de conclusão
- `buscar_tarefas()` - Busca tarefas por termo

### Estrutura de Dados

Cada tarefa é armazenada como um dicionário com os seguintes campos:

```python
{
    "descricao": str,           # Descrição da tarefa
    "prioridade": str,          # "baixa", "média" ou "alta"
    "concluida": bool,          # Status de conclusão
    "criada_em": str,           # Data e hora de criação
    "deadline": str | None      # Prazo limite (opcional)
}
```

---

## 💾 Persistência de Dados

As tarefas são automaticamente salvas em um arquivo `tarefas.json` no mesmo diretório do programa. O arquivo é criado automaticamente na primeira execução e atualizado após cada operação.

**Formato do arquivo:**
```json
[
  {
    "descricao": "Estudar Python",
    "prioridade": "alta",
    "concluida": false,
    "criada_em": "03/02/2026 14:30",
    "deadline": "15/02/2026"
  }
]
```

---

## 🔧 Melhorias Implementadas

Esta versão inclui diversas melhorias em relação à versão inicial:

### ✅ Código
- ✨ Arquitetura orientada a objetos com classe `TaskManager`
- 📝 Type hints completos para melhor legibilidade
- 📚 Docstrings detalhadas em todos os métodos
- 🛡️ Tratamento robusto de erros e exceções
- ✅ Validações de entrada do usuário
- 🧹 Código limpo seguindo PEP 8

### ✅ Funcionalidades
- 💾 Persistência automática em JSON
- 🎯 Sistema de prioridades (baixa, média, alta)
- 📅 Suporte a deadlines
- ✓ Status de conclusão de tarefas
- 🔍 Busca por palavras-chave
- 📊 Filtros (todas, pendentes, concluídas)
- ⚠️ Confirmação antes de excluir
- 🎨 Interface visual com ícones e emojis

### ✅ Experiência do Usuário
- 📋 Menu numerado intuitivo
- ✓ Feedback visual para todas as operações
- 🎨 Ícones coloridos para prioridades
- 📊 Contadores de tarefas
- ⌨️ Suporte a interrupção (Ctrl+C)

---

## 🛠️ Tecnologias Utilizadas

- **Python 3.10+** - Linguagem de programação
- **JSON** - Armazenamento de dados
- **Type Hints** - Tipagem estática
- **Match/Case** - Pattern matching (Python 3.10+)
- **Datetime** - Manipulação de datas

---

## 📊 Estrutura de Arquivos

```
Task Manager/
│
├── gerenciador_de_tarefas.py    # Código principal
├── tarefas.json                 # Arquivo de dados (criado automaticamente)
├── README.md                    # Documentação
└── Yahiko_rules.md             # Regras de desenvolvimento
```

---

## 🔮 Próximas Melhorias (Roadmap)

- [ ] Interface gráfica (GUI) com Tkinter ou PyQt
- [ ] Categorias/tags para tarefas
- [ ] Ordenação por prioridade/deadline
- [ ] Exportação para CSV/Excel
- [ ] Notificações de deadline próximo
- [ ] Estatísticas de produtividade
- [ ] Modo CLI com argumentos
- [ ] Testes unitários
- [ ] Interface web com Flask

---

## 📝 Licença e Créditos

<div align="center">

**© 2026 DBSolutions Lab - All rights reserved.**

**Software Engineering & SaaS Development by Diego Bernardes**

**© 2026 | Built with Resilience and Passion**

**Version 2.0.0**

</div>

---

## 🤝 Contribuições

Sugestões e melhorias são bem-vindas! Sinta-se à vontade para abrir issues ou pull requests.

---

## 📧 Contato

Para dúvidas ou sugestões, entre em contato através da DBSolutions Lab.

---

<div align="center">

**⭐ Se este projeto foi útil, considere dar uma estrela!**

</div>
