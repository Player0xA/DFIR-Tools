### IP Extractor – Versión 1 ###
Herramienta ligera y modular en Python diseñada para extraer direcciones IPv4 desde archivos basados en texto como .txt, .log, .csv, .json y .xml.
Construida con una arquitectura orientada a DFIR: confiable, eficiente en memoria y fácil de extender.

### Características ###
	• Extracción de direcciones IPv4 válidas mediante una expresión regular estricta.
	• Soporte para archivos tipo texto, procesados línea por línea.
	• Manejo seguro de archivos grandes (streaming, sin cargar todo en memoria).
	• Arquitectura modular y clara:
		○ ip_utils.py → Regex IPv4 + función de extracción
		○ parsers.py → Parser de archivos de texto
		○ core.py → Orquestador IPExtractor
		○ cli.py → CLI mínima
	• Sin dependencias externas en la versión 1.

### Estructura del Proyecto ###

IPExtractor/
│
├── ip_utils.py        
├── parsers.py        
├── core.py          
└── cli.py

### Uso ###

´´´
python cli.py sample.log
´´´

Salida Ordenada:
´´´
python cli.py sample.log --sort
´´´

Desde python:
´´´
from core import IPExtractor
extractor = IPExtractor()
ips = extractor.extract_from_file("evidence.log")
print(ips)
´´´

### Cómo Funciona ###
ip_utils.py
	• Contiene la expresión regular IPv4 compilada.
	• Proporciona extract_ips_from_text(), que devuelve una lista de IPs encontradas.
parsers.py
	• TextFileParser procesa el archivo línea por línea.
	• Ignora errores de codificación (errors="ignore").
	• Acumula IPs únicas usando un set.
core.py
	• IPExtractor valida la ruta del archivo.
	• Determina si la extensión es soportada.
	• Usa TextFileParser para extraer las IPs.
	• Devuelve el conjunto final de IPs únicas.
cli.py
	• Ofrece una interfaz mínima para ejecutar el extractor desde terminal.
	• Muestra IPs únicas (opcionalmente ordenadas).

### Tipos de Archivo Soportados (v1) ###
Archivos de texto:
	• .txt
	• .log
	• .csv
	• .json
	• .xml
	• .conf
	• .ini

### Limitaciones de la Versión 1 ###
	• No extrae:
		○ Dominios o URLs
		○ IPv6
	• No procesa:
		○ Archivos Excel (.xlsx)
		○ Archivos comprimidos (.zip, .7z)
	• No soporta:
		○ Escaneo recursivo de carpetas
		○ Salida en formatos JSON/CSV

### Hoja de Ruta (Próximas Versiones) ###
	• Soporte para dominios/FQDNs
	• Soporte para IPv6
	• Salida JSON/CSV
	• Parser para Excel (openpyxl)
	• Extracción de indicadores dentro de .zip/.7z
	• Objeto Indicators para múltiples IOCs
	• CLI más completa (múltiples formatos de salida)
