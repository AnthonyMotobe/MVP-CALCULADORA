# 🚀 Calculadora de Eficiência Empresarial

Sistema completo para análise de economia empresarial através de terceirização estratégica.

## 📋 Visão Geral

Uma ferramenta online gratuita onde empresas calculam **quanto tempo/custo podem economizar terceirizando** suas operações. O resultado detalhado é enviado via e-mail, gerando cadastros corporativos qualificados.

### 🎯 Objetivo do Negócio
- **Capturar leads B2B** de alta qualidade
- **Demonstrar valor** antes da venda
- **Automatizar** o processo de prospecção
- **Gerar relatórios profissionais** em PDF

## ✨ Funcionalidades

### 🖥️ Frontend
- ✅ Interface moderna e responsiva
- ✅ Calculadora interativa em tempo real
- ✅ Formulário de captura de leads
- ✅ Animações e feedback visual
- ✅ Validação de dados em tempo real

### ⚙️ Backend Python/Flask
- ✅ API REST para cálculos
- ✅ Banco de dados SQLite
- ✅ Geração automática de PDF
- ✅ Sistema de e-mail integrado
- ✅ Estatísticas do sistema
- ✅ Logs e monitoramento

### 📊 Tipos de Operação Suportados
1. **Call Center / Atendimento** - Economia até 40%
2. **Back Office / Administrativo** - Economia até 30%
3. **Suporte de TI** - Economia até 25%
4. **Contabilidade** - Economia até 35%
5. **Marketing Digital** - Economia até 20%
6. **Logística** - Economia até 30%

## 🚀 Como Executar

### Opção 1: Execução Rápida
```bash
python run_server.py
```

### Opção 2: Execução Manual
```bash
# 1. Instalar dependências
pip install flask flask-cors reportlab

# 2. Executar aplicação
python app.py

# 3. Acessar no navegador
http://localhost:5000
```

## 📁 Estrutura do Projeto

```
calculadora-eficiencia/
│
├── app.py                 # Aplicação principal Flask
├── run_server.py          # Script de inicialização
├── requirements.txt       # Dependências Python
├── README.md             # Documentação
│
├── templates/
│   └── index.html        # Frontend integrado
│
├── static/               # Arquivos estáticos (CSS/JS)
├── reports/             # PDFs gerados
└── calculadora.db       # Banco de dados SQLite
```

## 🔗 Endpoints da API

### `POST /api/calculate`
Realiza cálculos de economia
```json
{
  "employees": 10,
  "avgSalary": 5000,
  "hoursWeek": 40,
  "operationType": "call-center",
  "infrastructure": 15000,
  "benefits": 80,
  "productivity": 80
}
```

### `POST /api/send-report`
Envia relatório por e-mail
```json
{
  "email": "contato@empresa.com",
  "company": "Empresa ABC",
  "name": "João Silva",
  "position": "Diretor",
  "calculationData": { ... }
}
```

### `GET /api/stats`
Retorna estatísticas do sistema
```json
{
  "total_calculations": 150,
  "by_operation": {"call-center": 50, ...},
  "total_estimated_savings": 5000000
}
```

## 💡 Para a Apresentação

### 🎬 Demonstração Sugerida

1. **Abertura** (2 min)
   - Mostrar problema: empresas gastam muito com operações internas
   - Apresentar solução: calculadora de economia

2. **Demo da Ferramenta** (5 min)
   - Preencher dados de empresa fictícia
   - Mostrar cálculos em tempo real
   - Demonstrar cadastro e geração de PDF
   - Mostrar estatísticas do sistema

3. **Resultados Esperados** (2 min)
   - Volume de leads qualificados
   - Taxa de conversão esperada
   - ROI do investimento em desenvolvimento

### 📊 Dados Para Demo
```
Empresa: TechCorp Soluções
Funcionários: 25
Salário Médio: R$ 6.000
Operação: Suporte de TI
Infraestrutura: R$ 35.000
Encargos: 80%
Produtividade: 80%

Resultado: ~R$ 45.000/mês de economia
```

### 🎯 Pontos de Destaque

1. **Interface Profissional**: Design moderno que transmite confiança
2. **Cálculos Realistas**: Baseados em dados de mercado
3. **Relatório Detalhado**: PDF profissional com recomendações
4. **Captura de Leads**: Dados estruturados para equipe comercial
5. **Escalabilidade**: Arquitetura preparada para grande volume

## 📈 Métricas e KPIs

### 🎯 Objetivos de Negócio
- **500+ cálculos/mês** no primeiro trimestre
- **Taxa de conversão de 15%** (leads → reuniões)
- **ROI de 300%** no primeiro ano
- **Ticket médio: R$ 50.000/mês** em contratos

### 📊 Métricas Técnicas
- **Tempo de carregamento < 2s**
- **99.9% de uptime**
- **Suporte a 1000+ usuários simultâneos**
- **Backup automático diário**

## 🔧 Próximos Desenvolvimentos

### Fase 2 (Próximas 4 semanas)
- [ ] Integração com CRM (Salesforce/HubSpot)
- [ ] Dashboard administrativo
- [ ] A/B testing da interface
- [ ] Integração com Google Analytics
- [ ] Sistema de notificações WhatsApp

### Fase 3 (2-3 meses)
- [ ] Versão mobile app
- [ ] Calculadora embarcada para parceiros
- [ ] Sistema de agendamento de reuniões
- [ ] Inteligência artificial para recomendações

## 🛠️ Stack Tecnológico

- **Backend**: Python 3.8+ / Flask
- **Frontend**: HTML5 / CSS3 / JavaScript ES6+
- **Banco de Dados**: SQLite (dev) / PostgreSQL (prod)
- **PDF**: ReportLab
- **E-mail**: SMTP / SendGrid
- **Deploy**: Docker / AWS / Heroku

## 📞 Contato

Para dúvidas sobre implementação ou apresentação:
- 📧 desenvolvimento@empresa.com
- 📱 WhatsApp: (11) 99999-9999

---

## 🏆 Conclusão

Esta calculadora representa uma **ferramenta de marketing digital avançada** que:

✅ **Gera valor real** para prospects  
✅ **Captura leads qualificados**  
✅ **Automatiza prospecção**  
✅ **Demonstra expertise técnica**  
✅ **Escala rapidamente**  

**Investimento inicial baixo, potencial de ROI altíssimo!**