#!/usr/bin/env python3
"""
Script de inicialização rápida para a Calculadora de Eficiência Empresarial
Execute: python run_server.py
"""

import sys
import subprocess
import os

def check_dependencies():
    """Verifica e instala dependências necessárias"""
    required_packages = [
        'flask',
        'flask-cors', 
        'reportlab'
    ]
    
    print("🔍 Verificando dependências...")
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"✅ {package} já instalado")
        except ImportError:
            print(f"📦 Instalando {package}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            print(f"✅ {package} instalado com sucesso")

def create_directories():
    """Cria diretórios necessários"""
    directories = ['templates', 'static', 'reports']
    
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"📁 Diretório '{directory}' criado")

def show_info():
    """Mostra informações importantes"""
    print("\n" + "="*60)
    print("🚀 CALCULADORA DE EFICIÊNCIA EMPRESARIAL")
    print("="*60)
    print("📊 Acesse: http://localhost:5000")
    print("📈 API Stats: http://localhost:5000/api/stats")
    print("💾 Banco de dados: calculadora.db")
    print("📧 E-mails: Modo simulação (para desenvolvimento)")
    print("="*60)
    print("\n💡 DICAS PARA APRESENTAÇÃO:")
    print("• Use dados realistas: 10-50 funcionários")
    print("• Salários: R$ 3.000 - R$ 8.000")
    print("• Infraestrutura: R$ 10.000 - R$ 50.000")
    print("• Teste diferentes tipos de operação")
    print("• Demonstre o cadastro e geração de PDF")
    print("="*60)

def main():
    """Função principal"""
    print("🚀 Iniciando Calculadora de Eficiência Empresarial...\n")
    
    # Verificar dependências
    check_dependencies()
    
    # Criar diretórios
    create_directories()
    
    # Mostrar informações
    show_info()
    
    # Importar e executar a aplicação
    try:
        from app import app
        print("\n🌟 Servidor iniciado com sucesso!")
        print("⏹️  Pressione Ctrl+C para parar o servidor")
        app.run(debug=True, host='0.0.0.0', port=5000)
    except ImportError as e:
        print(f"❌ Erro ao importar aplicação: {e}")
        print("Certifique-se de que o arquivo 'app.py' está no mesmo diretório")
    except Exception as e:
        print(f"❌ Erro ao iniciar servidor: {e}")

if __name__ == "__main__":
    main()