# Automation Workflow System

## Descripción General

Automation Workflow System es un sistema backend orientado a eventos (event-driven) diseñado para automatizar el procesamiento de datos desde su recepción hasta la ejecución de acciones, sin intervención humana.

El sistema permite:

* Recibir eventos externos (pedidos, registros, datos)
* Procesarlos mediante lógica de negocio
* Almacenar la información en base de datos
* Ejecutar acciones automáticas basadas en decisiones

---

## Arquitectura

El sistema sigue una arquitectura desacoplada basada en contenedores:

```text
Cliente / Sistema externo
        ↓
     Webhook
        ↓
       n8n (Orquestación)
        ↓
     FastAPI (Lógica de negocio)
        ↓
   PostgreSQL (Persistencia)
        ↓
       n8n (Automatización)
        ↓
Servicios externos / Notificaciones
```

---

## Stack Tecnológico

### Backend

* FastAPI (Python)
* SQLAlchemy

### Orquestación

* n8n

### Base de datos

* PostgreSQL

### Infraestructura

* Docker
* Docker Compose

---

## Estructura del Proyecto

```text
automation-system/
│
├── backend/
│   ├── app/
│   │   ├── db/
│   │   ├── models/
│   │   ├── routes/
│   │   ├── services/
│   │   └── main.py
│   ├── .env
│   ├── Dockerfile
│   └── requirements.txt
│
├── flujo_n8n/
│   └── FastAPI.json
│
├── docker-compose.yml
```

---

## Flujo de Datos

1. Un sistema externo envía un request al webhook de n8n.
2. n8n recibe el evento y lo envía a FastAPI.
3. FastAPI procesa la información aplicando reglas de negocio.
4. Los datos se almacenan en PostgreSQL.
5. n8n evalúa condiciones y ejecuta acciones según el resultado.

---

## Instalación y Ejecución

### 1. Clonar repositorio

```bash
git clone https://github.com/tu-usuario/automation-system.git
cd automation-system
```

---

### 2. Levantar el entorno

```bash
docker-compose up --build
```

---

### 3. Acceso a servicios

* FastAPI: http://localhost:8000
* Documentación Swagger: http://localhost:8000/docs
* n8n: http://localhost:5678

---

## Esquema de Base de Datos

Tabla principal:

```sql
orders (
  id SERIAL PRIMARY KEY,
  customer_name TEXT,
  total NUMERIC,
  priority TEXT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

---

## Pruebas con Postman

### 1. Prueba directa al backend (FastAPI)

**Endpoint**

```
POST http://localhost:8000/orders
```

**Body**

```json
{
  "customer_name": "Ana",
  "total": 1500
}
```

**Respuesta esperada**

```json
{
  "message": "Order saved",
  "order_id": 1,
  "priority": "high"
}
```

---

### 2. Prueba completa (flujo automatizado con n8n)

**Endpoint**

```
POST http://localhost:5678/webhook/new-order
```

**Body**

```json
{
  "customer_name": "Jorge",
  "total": 2000
}
```

---

## Flujo esperado

* n8n recibe el request mediante webhook
* n8n envía los datos a FastAPI
* FastAPI procesa y guarda en PostgreSQL
* n8n evalúa la respuesta
* Se ejecuta lógica condicional (por ejemplo, prioridad alta)

---

## Verificación en Base de Datos

Acceder al contenedor:

```bash
docker exec -it postgres_db psql -U admin -d automation
```

Consulta:

```sql
SELECT * FROM orders;
```

---

## Lógica de Negocio

La prioridad del pedido se determina según el monto:

```python
if total > 1000:
    priority = "high"
else:
    priority = "normal"
```

---

## Funcionalidades Implementadas

* Recepción de eventos vía webhook
* Procesamiento automático de datos
* Persistencia en PostgreSQL
* Orquestación de flujos con n8n
* Evaluación condicional de datos

---

## Mejoras Futuras

* Integración con servicios de notificación (email, mensajería)
* Dashboard de análisis de datos
