import json
import csv

input_file = '/Users/wuilliam321/personal/cashea/cuotas.json'
output_file = '/Users/wuilliam321/personal/cashea/output_cuotas.txt'

with open(input_file, 'r', encoding='utf-8') as f:
    data = json.load(f)
    
query_data = data.get('queryData', {})

# Get the length of the lists
if not query_data:
    print("No queryData found in the JSON file.")
    exit()

keys = list(query_data.keys())
num_rows = len(query_data[keys[0]])

# Define headers based on headers.txt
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
                val = query_data.get('fecha_cuota', [])[i] if 'fecha_cuota' in query_data else ''
            elif header == 'Nro Cuota Pagada':
                val = query_data.get('nro_cuota', [])[i] if 'nro_cuota' in query_data else ''
            elif header == 'Cuenta':
                val = query_data.get('bankholder', [])[i] if 'bankholder' in query_data else ''
            elif header == 'Monto Pagado en USD':
                val = query_data.get('monto_cuota', [])[i] if 'monto_cuota' in query_data else ''
                if val != '': val = str(val).replace('.', ',')
            elif header == '# Orden':
                val = query_data.get('nro_orden', [])[i] if 'nro_orden' in query_data else ''
            elif header == 'Sucursal':
                val = query_data.get('sucursal', [])[i] if 'sucursal' in query_data else ''
            elif header == 'Monto Asignado':
                val = query_data.get('monto_cuota', [])[i] if 'monto_cuota' in query_data else ''
                if val != '': val = str(val).replace('.', ',')
            elif header == 'Moneda':
                val = 'VES'
            # The following fields are left blank by design as they aren't provided by cuotas.json
            elif header in ['# Referencia', 'Método de Pago', 'Monto Pagado en VES', 'Fecha de Tasa de Cambio', 'Tasa de Cambio', '# Factura']:
                val = ''
            else:
                val = ''
            row.append(val)
        
        writer.writerow(row)

print(f"Parsed {num_rows} rows and saved to {output_file}")
