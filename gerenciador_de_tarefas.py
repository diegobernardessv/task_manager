"""
Task Manager - Gerenciador de Tarefas
Um gerenciador de tarefas simples e eficiente em Python.

© 2026 DBSolutions Lab - All rights reserved.
Software Engineering & SaaS Development by Diego Bernardes
"""

import json
import os
from datetime import datetime
from typing import List, Dict, Optional


class TaskManager:
    """Classe principal para gerenciar tarefas."""
    
    def __init__(self, arquivo: str = "tarefas.json"):
        """
        Inicializa o gerenciador de tarefas.
        
        Args:
            arquivo: Nome do arquivo para persistência das tarefas
        """
        self.arquivo = arquivo
        self.tarefas: List[Dict] = []
        self.carregar_tarefas()
    
    def carregar_tarefas(self) -> None:
        """Carrega as tarefas do arquivo JSON."""
        if os.path.exists(self.arquivo):
            try:
                with open(self.arquivo, 'r', encoding='utf-8') as f:
                    self.tarefas = json.load(f)
                print(f"✓ {len(self.tarefas)} tarefa(s) carregada(s) com sucesso!")
            except json.JSONDecodeError:
                print("⚠ Erro ao carregar o arquivo de tarefas. Iniciando com lista vazia.")
                self.tarefas = []
        else:
            print("ℹ Nenhum arquivo de tarefas encontrado. Iniciando nova lista.")
    
    def salvar_tarefas(self) -> None:
        """Salva as tarefas no arquivo JSON."""
        try:
            with open(self.arquivo, 'w', encoding='utf-8') as f:
                json.dump(self.tarefas, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"✗ Erro ao salvar tarefas: {e}")
    
    def adicionar_tarefa(self, descricao: str, prioridade: str = "média", deadline: Optional[str] = None) -> None:
        """
        Adiciona uma nova tarefa.
        
        Args:
            descricao: Descrição da tarefa
            prioridade: Prioridade da tarefa (baixa, média, alta)
            deadline: Data limite no formato DD/MM/YYYY (opcional)
        """
        if not descricao.strip():
            print("✗ A descrição da tarefa não pode estar vazia!")
            return
        
        tarefa = {
            "descricao": descricao.strip(),
            "prioridade": prioridade.lower(),
            "concluida": False,
            "criada_em": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "deadline": deadline
        }
        
        self.tarefas.append(tarefa)
        self.salvar_tarefas()
        print(f"✓ Tarefa adicionada com sucesso! (Total: {len(self.tarefas)})")
    
    def mostrar_tarefas(self, filtro: Optional[str] = None) -> None:
        """
        Mostra todas as tarefas ou filtra por status.
        
        Args:
            filtro: 'concluidas', 'pendentes' ou None para todas
        """
        if not self.tarefas:
            print("ℹ Nenhuma tarefa cadastrada.")
            return
        
        tarefas_filtradas = self.tarefas
        
        if filtro == "concluidas":
            tarefas_filtradas = [t for t in self.tarefas if t["concluida"]]
            print("\n📋 TAREFAS CONCLUÍDAS:")
        elif filtro == "pendentes":
            tarefas_filtradas = [t for t in self.tarefas if not t["concluida"]]
            print("\n📋 TAREFAS PENDENTES:")
        else:
            print(f"\n📋 TODAS AS TAREFAS ({len(self.tarefas)}):")
        
        if not tarefas_filtradas:
            print("   Nenhuma tarefa encontrada.")
            return
        
        for index, tarefa in enumerate(tarefas_filtradas, 1):
            status = "✓" if tarefa["concluida"] else "○"
            prioridade_icon = {"alta": "🔴", "média": "🟡", "baixa": "🟢"}.get(tarefa["prioridade"], "⚪")
            deadline_str = f" | 📅 {tarefa['deadline']}" if tarefa.get("deadline") else ""
            
            print(f"{index}. [{status}] {prioridade_icon} {tarefa['descricao']}{deadline_str}")
        print()
    
    def editar_tarefa(self, numero: int, nova_descricao: str) -> None:
        """
        Edita a descrição de uma tarefa.
        
        Args:
            numero: Número da tarefa (baseado em 1)
            nova_descricao: Nova descrição da tarefa
        """
        if not self._validar_numero(numero):
            return
        
        if not nova_descricao.strip():
            print("✗ A nova descrição não pode estar vazia!")
            return
        
        self.tarefas[numero - 1]["descricao"] = nova_descricao.strip()
        self.salvar_tarefas()
        print("✓ Tarefa editada com sucesso!")
    
    def excluir_tarefa(self, numero: int) -> None:
        """
        Exclui uma tarefa.
        
        Args:
            numero: Número da tarefa (baseado em 1)
        """
        if not self._validar_numero(numero):
            return
        
        tarefa = self.tarefas[numero - 1]
        confirmacao = input(f"Tem certeza que deseja excluir '{tarefa['descricao']}'? (s/n): ")
        
        if confirmacao.lower() == 's':
            self.tarefas.pop(numero - 1)
            self.salvar_tarefas()
            print("✓ Tarefa excluída com sucesso!")
        else:
            print("✗ Operação cancelada.")
    
    def marcar_concluida(self, numero: int) -> None:
        """
        Marca uma tarefa como concluída ou pendente.
        
        Args:
            numero: Número da tarefa (baseado em 1)
        """
        if not self._validar_numero(numero):
            return
        
        tarefa = self.tarefas[numero - 1]
        tarefa["concluida"] = not tarefa["concluida"]
        status = "concluída" if tarefa["concluida"] else "pendente"
        self.salvar_tarefas()
        print(f"✓ Tarefa marcada como {status}!")
    
    def buscar_tarefas(self, termo: str) -> None:
        """
        Busca tarefas por termo na descrição.
        
        Args:
            termo: Termo de busca
        """
        resultados = [t for t in self.tarefas if termo.lower() in t["descricao"].lower()]
        
        if not resultados:
            print(f"ℹ Nenhuma tarefa encontrada com o termo '{termo}'.")
            return
        
        print(f"\n🔍 RESULTADOS DA BUSCA '{termo}' ({len(resultados)}):")
        for index, tarefa in enumerate(resultados, 1):
            status = "✓" if tarefa["concluida"] else "○"
            print(f"{index}. [{status}] {tarefa['descricao']}")
        print()
    
    def _validar_numero(self, numero: int) -> bool:
        """
        Valida se o número da tarefa é válido.
        
        Args:
            numero: Número da tarefa
            
        Returns:
            True se válido, False caso contrário
        """
        if numero < 1 or numero > len(self.tarefas):
            print(f"✗ Número inválido! Escolha entre 1 e {len(self.tarefas)}.")
            return False
        return True


def exibir_menu() -> None:
    """Exibe o menu de opções."""
    print("\n" + "=" * 50)
    print("  GERENCIADOR DE TAREFAS - DBSolutions Lab")
    print("=" * 50)
    print("1. Adicionar tarefa")
    print("2. Mostrar todas as tarefas")
    print("3. Mostrar tarefas pendentes")
    print("4. Mostrar tarefas concluídas")
    print("5. Editar tarefa")
    print("6. Excluir tarefa")
    print("7. Marcar como concluída/pendente")
    print("8. Buscar tarefa")
    print("9. Sair")
    print("=" * 50)


def main() -> None:
    """Função principal do programa."""
    gerenciador = TaskManager()
    
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()
        
        try:
            match opcao:
                case '1':
                    descricao = input("Descrição da tarefa: ")
                    prioridade = input("Prioridade (baixa/média/alta) [média]: ").strip() or "média"
                    deadline = input("Deadline (DD/MM/YYYY) [opcional]: ").strip() or None
                    gerenciador.adicionar_tarefa(descricao, prioridade, deadline)
                
                case '2':
                    gerenciador.mostrar_tarefas()
                
                case '3':
                    gerenciador.mostrar_tarefas("pendentes")
                
                case '4':
                    gerenciador.mostrar_tarefas("concluidas")
                
                case '5':
                    gerenciador.mostrar_tarefas()
                    numero = int(input("Número da tarefa para editar: "))
                    nova_descricao = input("Nova descrição: ")
                    gerenciador.editar_tarefa(numero, nova_descricao)
                
                case '6':
                    gerenciador.mostrar_tarefas()
                    numero = int(input("Número da tarefa para excluir: "))
                    gerenciador.excluir_tarefa(numero)
                
                case '7':
                    gerenciador.mostrar_tarefas()
                    numero = int(input("Número da tarefa: "))
                    gerenciador.marcar_concluida(numero)
                
                case '8':
                    termo = input("Termo de busca: ")
                    gerenciador.buscar_tarefas(termo)
                
                case '9':
                    print("\n👋 Até mais!")
                    print("© 2026 DBSolutions Lab - All rights reserved.")
                    print("Software Engineering & SaaS Development by Diego Bernardes")
                    break
                
                case _:
                    print("✗ Opção inválida! Tente novamente.")
        
        except ValueError:
            print("✗ Erro: Digite um número válido!")
        except KeyboardInterrupt:
            print("\n\n👋 Programa interrompido. Até mais!")
            break
        except Exception as e:
            print(f"✗ Erro inesperado: {e}")


if __name__ == "__main__":
    main()