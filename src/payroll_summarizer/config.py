"""Domain configuration for Payroll Hours Summarizer."""

TITLE = 'Payroll Hours Summarizer'
PROBLEM = 'Payroll preparation is error-prone when hours come from multiple timesheets.'
TARGET_CUSTOMERS = 'Cleaning companies, restaurants, workshops, and hourly service teams.'
FIELDS = {'employee_id': 'str', 'employee': 'str', 'regular_hours': 'float', 'overtime_hours': 'float', 'hourly_wage': 'float', 'overtime_multiplier': 'float'}
DERIVED_FIELDS = [{'name': 'regular_pay', 'op': 'multiply', 'fields': ['regular_hours', 'hourly_wage']}, {'name': 'overtime_pay', 'op': 'multiply3', 'fields': ['overtime_hours', 'hourly_wage', 'overtime_multiplier']}, {'name': 'gross_pay', 'op': 'add', 'fields': ['regular_pay', 'overtime_pay']}]
KPI_DEFINITIONS = [{'label': 'Gross payroll', 'op': 'sum', 'field': 'gross_pay'}, {'label': 'Overtime hours', 'op': 'sum', 'field': 'overtime_hours'}, {'label': 'Employees', 'op': 'count'}]
ALERT_RULES = [{'field': 'overtime_hours', 'op': 'gt', 'value': 20, 'message': 'High overtime requires review'}]
SAMPLE_RECORDS = [{'employee_id': 'E001', 'employee': 'Anna Keller', 'regular_hours': 160, 'overtime_hours': 6, 'hourly_wage': 22, 'overtime_multiplier': 1.25}, {'employee_id': 'E002', 'employee': 'David Weber', 'regular_hours': 152, 'overtime_hours': 2, 'hourly_wage': 19.5, 'overtime_multiplier': 1.25}]
