# Informe de Auditoría: Control de Accesos Lógicos (Sistema ERP)

**Fecha:** 26 Octubre 2023
**Auditor:** Malespina Camil
**Referencia:** ISO 27001 - A.9.2.6 (Eliminación o ajuste de los derechos de acceso)

## 1. Objetivo
Verificar que los derechos de acceso de los empleados y contratistas externos a la información y a las instalaciones de procesamiento de información se eliminen al finalizar su empleo.

## 2. Alcance
* **Sistema Auditado:** ERP Finanzas & Ventas.
* **Periodo Revisado:** Q3 2023.
* **Fuentes de Información:** Reporte de Bajas de RR.HH. vs. Listado de Usuarios Activos del Sistema.

## 3. Metodología
Se realizó una conciliación automatizada entre la base de datos de nómina (RR.HH.) y la base de usuarios del sistema ERP utilizando identificadores únicos de empleado.

## 4. Hallazgos Identificados

### Hallazgo #1: Acceso activo de usuarios dados de baja

**Prioridad:** Alta 🔴

**Condición:**
Se identificó 1 usuario (**ID: EMP003**) cuyo contrato finalizó el 30/09/2023, pero que mantiene estado "Activo" en el sistema ERP al 26/10/2023.

**Criterio:**
Política de Seguridad de la Información, Sección 5.2: *"Las credenciales de acceso deben ser revocadas dentro de las 24 horas siguientes a la notificación de baja del empleado."*

**Causa Raíz:**
El proceso de notificación de bajas entre RR.HH. y el departamento de TI se realiza manualmente vía correo electrónico, lo que genera errores u omisiones.

**Riesgo:**
Posibilidad de acceso no autorizado a datos sensibles de ventas y manipulación de información por parte de ex-empleados (Fuga de Información).

**Recomendación:**
1.  Inhabilitar inmediatamente el usuario EMP003.
2.  Implementar un sistema de tickets automatizado que obligue el cierre de accesos al procesar una baja en RR.HH.
3.  Realizar una revisión de accesos (User Access Review) de forma mensual en lugar de trimestral.

---
*Fin del reporte*