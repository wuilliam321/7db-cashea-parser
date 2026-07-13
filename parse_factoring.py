import json
import csv

input_file = '/Users/wuilliam321/personal/cashea/factoring.json'
output_file = '/Users/wuilliam321/personal/cashea/output_factoring.txt'

with open(input_file, 'r', encoding='utf-8') as f:
    data = json.load(f)
    
query_data = data.get('queryData', {})

if not query_data:
    print("No queryData found in the JSON file.")
    exit()

keys = list(query_data.keys())
if not keys:
    print("No keys found in queryData.")
    exit()

num_rows = len(query_data[keys[0]])

headers = [
    '# Referencia',
    'Fecha de Transacción',
    'Nro Cuota Pagada',
    'Moneda',
    'Método de Pago',
    'Cuenta',
    'Monto Pagado en USD',
    'Monto Pagado en VES',
    'Fecha de Tasa de Cambio',
    'Tasa de Cambio',
    '# Orden',
    '# Factura',
    'Sucursal',
    'Monto Asignado'
]

with open(output_file, 'w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f, delimiter='\t')
    writer.writerow(headers)
    
    for i in range(num_rows):
        row = []
        for header in headers:
            if header == 'Fecha de Transacción':
                val = query_data.get('Fecha Recompra', [])[i] if 'Fecha Recompra' in query_data else ''
            elif header == 'Nro Cuota Pagada':
                val = query_data.get('Nro de cuota', [])[i] if 'Nro de cuota' in query_data else ''
            elif header == 'Monto Pagado en USD':
                val = query_data.get('Costo por cuota', [])[i] if 'Costo por cuota' in query_data else ''
                if val != '': val = str(val).replace('.', ',')
            elif header == '# Orden':
                val = query_data.get('Orden', [])[i] if 'Orden' in query_data else ''
            elif header == '# Factura':
                val = query_data.get('Factura', [])[i] if 'Factura' in query_data else ''
            elif header == 'Monto Asignado':
                val = query_data.get('Costo por cuota', [])[i] if 'Costo por cuota' in query_data else ''
                if val != '': val = str(val).replace('.', ',')
            elif header == 'Moneda':
                val = 'VES'
            # Factoring specific fields that are missing in the JSON
            elif header in ['# Referencia', 'Método de Pago', 'Cuenta', 'Monto Pagado en VES', 'Fecha de Tasa de Cambio', 'Tasa de Cambio', 'Sucursal']:
                val = ''
            else:
                val = ''
            row.append(val)
        
        writer.writerow(row)

print(f"Parsed {num_rows} rows and saved to {output_file}")
