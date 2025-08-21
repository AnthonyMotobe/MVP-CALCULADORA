from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import sqlite3
import json
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)

# Dados de referência para diferentes tipos de operação
OPERATION_DATA = {
    'call-center': {
        'name': 'Call Center / Atendimento',
        'outsourcing_cost': 0.6,
        'efficiency_gain': 25,
        'description': 'Operações de atendimento ao cliente e televendas'
    },
    'back-office': {
        'name': 'Back Office / Administrativo',
        'outsourcing_cost': 0.7,
        'efficiency_gain': 30,
        'description': 'Processos administrativos e suporte interno'
    },
    'it-support': {
        'name': 'Suporte de TI',
        'outsourcing_cost': 0.75,
        'efficiency_gain': 35,
        'description': 'Suporte técnico e manutenção de sistemas'
    },
    'accounting': {
        'name': 'Contabilidade',
        'outsourcing_cost': 0.65,
        'efficiency_gain': 40,
        'description': 'Processos contábeis e fiscais'
    },
    'marketing': {
        'name': 'Marketing Digital',
        'outsourcing_cost': 0.8,
        'efficiency_gain': 20,
        'description': 'Campanhas digitais e gestão de conteúdo'
    },
    'logistics': {
        'name': 'Logística',
        'outsourcing_cost': 0.7,
        'efficiency_gain': 25,
        'description': 'Gestão de estoque e distribuição'
    }
}

def init_db():
    """Inicializa o banco de dados"""
    conn = sqlite3.connect('calculadora.db')
    c = conn.cursor()
    
    c.execute('''CREATE TABLE IF NOT EXISTS calculations
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  email TEXT NOT NULL,
                  company TEXT NOT NULL,
                  name TEXT NOT NULL,
                  position TEXT NOT NULL,
                  calculation_data TEXT NOT NULL,
                  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    
    conn.commit()
    conn.close()

def calculate_savings(data):
    """Realiza os cálculos de economia"""
    employees = int(data['employees'])
    avg_salary = float(data['avgSalary'])
    hours_week = float(data['hoursWeek'])
    operation_type = data['operationType']
    infrastructure = float(data['infrastructure'])
    benefits = float(data['benefits']) / 100
    productivity = float(data['productivity']) / 100
    
    # Cálculos principais
    total_salary_cost = employees * avg_salary * (1 + benefits)
    current_monthly_cost = total_salary_cost + infrastructure
    
    operation_info = OPERATION_DATA[operation_type]
    outsourcing_monthly_cost = current_monthly_cost * operation_info['outsourcing_cost']
    
    monthly_savings = current_monthly_cost - outsourcing_monthly_cost
    yearly_savings = monthly_savings * 12
    
    efficiency_gain = operation_info['efficiency_gain']
    roi = (yearly_savings / (current_monthly_cost * 12)) * 100
    
    return {
        'employees': employees,
        'operation_type': operation_type,
        'operation_name': operation_info['name'],
        'current_monthly_cost': current_monthly_cost,
        'outsourcing_monthly_cost': outsourcing_monthly_cost,
        'monthly_savings': monthly_savings,
        'yearly_savings': yearly_savings,
        'efficiency_gain': efficiency_gain,
        'roi': roi
    }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/calculate', methods=['POST'])
def api_calculate():
    """API para realizar cálculos"""
    try:
        data = request.json
        results = calculate_savings(data)
        return jsonify({
            'success': True,
            'data': results
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/api/send-report', methods=['POST'])
def api_send_report():
    """API para enviar relatório"""
    try:
        data = request.json
        
        # Salvar no banco de dados
        conn = sqlite3.connect('calculadora.db')
        c = conn.cursor()
        
        c.execute('''INSERT INTO calculations 
                     (email, company, name, position, calculation_data)
                     VALUES (?, ?, ?, ?, ?)''',
                  (data['email'], data['company'], data['name'], 
                   data['position'], json.dumps(data['calculationData'])))
        
        calc_id = c.lastrowid
        conn.commit()
        conn.close()
        
        print(f"📊 Nova análise salva: {data['company']} - {data['email']}")
        
        return jsonify({
            'success': True,
            'message': 'Relatório enviado com sucesso!',
            'calculation_id': calc_id
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/stats')
def api_stats():
    """API para estatísticas do sistema"""
    try:
        conn = sqlite3.connect('calculadora.db')
        c = conn.cursor()
        
        # Total de cálculos
        c.execute('SELECT COUNT(*) FROM calculations')
        total_calculations = c.fetchone()[0]
        
        # Economia total estimada
        c.execute('SELECT SUM(json_extract(calculation_data, "$.yearly_savings")) FROM calculations')
        total_savings = c.fetchone()[0] or 0
        
        conn.close()
        
        return jsonify({
            'total_calculations': total_calculations,
            'total_estimated_savings': total_savings
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Criar diretórios necessários
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    
    # Inicializar banco
    init_db()
    
    print("🚀 Calculadora de Eficiência Empresarial")
    print("📊 Acesse: http://localhost:5000")
    print("💾 Banco de dados: calculadora.db")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
