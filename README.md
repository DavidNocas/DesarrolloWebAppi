<div align="center">

# 🛵 DomiSmart AI

### Una experiencia de domicilios más inteligente, rápida y organizada

Prototipo web con **tres perfiles** conectados a la misma operación: **Cliente**, **Domiciliario** y **Administrador**, con mapa de entregas y asignación sugerida por inteligencia artificial.

![HTML](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![Estado](https://img.shields.io/badge/Estado-Prototipo-e8541e?style=for-the-badge)

</div>

---

## 📖 ¿Qué es DomiSmart AI?

DomiSmart AI es una propuesta de plataforma de domicilios pensada para centralizar la operación de un comercio: el cliente hace su pedido, el sistema recomienda qué domiciliario asignar y el administrador supervisa todo desde un solo panel.

Este repositorio contiene un **prototipo funcional** que permite recorrer el flujo completo, desde que el cliente pide hasta que el pedido es entregado.

> 🎓 Proyecto de **Ingeniería de Sistemas · 2026**

---

## ✨ Perfiles y funciones

### 🍔 Cliente
- Explora el menú del comercio (Burger Lab) con productos y precios.
- Arma su carrito, indica dirección, barrio y método de pago.
- Confirma el pedido y ve el **total con domicilio**.
- Sigue el pedido en tiempo real: tiempo estimado, domiciliario asignado y estado de la entrega.
- Consulta el historial en **Mis pedidos**.

### 🛵 Domiciliario
- Cambia su disponibilidad (disponible / ocupado).
- Recibe el servicio asignado con **ruta sugerida**, distancia y tiempo estimado.
- Avanza el pedido: **Aceptar → Recoger → Entregar**.

### 📊 Administrador
- Panel con indicadores: pedidos del día, pedidos en camino, repartidores libres y ventas estimadas.
- **Mapa de entregas en vivo** con pedidos y domiciliarios.
- **Asignación sugerida por IA**: recomienda el domiciliario más cercano y disponible, y el administrador **revisa y confirma**.
- Opción de **asignación automática**.
- Tablas de pedidos y domiciliarios.

---

## 🧠 ¿Cómo funciona la asignación inteligente?

1. 📥 **Pedido recibido:** el cliente registra el pedido y su dirección.
2. 🔎 **Análisis:** el sistema revisa la ubicación y la disponibilidad de los domiciliarios.
3. 💡 **Recomendación:** se sugiere al domiciliario libre con **menor distancia** al destino y se calcula el tiempo estimado.
4. 📍 **Seguimiento:** cliente y administrador consultan el avance de la entrega.

> La recomendación es una **ayuda para el administrador**; no reemplaza la supervisión humana.

---

## 🚀 Cómo usarlo

No necesita instalación ni servidor.

1. Descarga o clona el repositorio.
2. Abre el archivo **`index.html`** en tu navegador (doble clic).
3. Cambia de perfil con los botones de la parte superior.

```bash
git clone https://github.com/TU_USUARIO/NOMBRE_REPO.git
cd NOMBRE_REPO
# abre index.html en el navegador
```

---

## 🎬 Guion de demostración

| Paso | Perfil | Acción |
|:---:|---|---|
| 1 | 🍔 Cliente | Agrega productos al carrito y confirma el pedido |
| 2 | 📊 Administrador | Revisa la sugerencia de la IA y pulsa **Confirmar asignación** |
| 3 | 🛵 Domiciliario | Acepta el servicio, recoge y entrega el pedido |
| 4 | 🍔 Cliente | Ve cómo cambia el estado hasta **Entregado** |

💡 En el panel del administrador, el botón **Cargar pedidos de ejemplo** llena el tablero para exponer más rápido. **Reiniciar demo** lo deja en blanco.

---

## 🗂️ Estructura del proyecto

```
📦 domismart
 ┣ 📄 index.html   → aplicación completa (HTML + CSS + JavaScript)
 ┣ 📄 README.md    → documentación
 ┗ 📄 .gitignore
```

---

## ⚠️ Alcance del prototipo

- Es una **demostración**: no hay base de datos ni servidor.
- Los datos se guardan en el **navegador** de cada persona (se pueden reiniciar).
- El mapa usa una **cuadrícula simulada**, no un mapa real.
- Los pagos son simulados.

---

## 🔮 Próximos pasos

- [ ] Conectar un mapa real con geolocalización
- [ ] Base de datos y cuentas de usuario
- [ ] Notificaciones y pagos reales
- [ ] Motor de asignación con más criterios (tráfico, carga de trabajo)
- [ ] Reportes para el administrador

---

## 🤝 Cómo colaborar

```bash
git checkout -b nombre-de-tu-rama
git add .
git commit -m "Describe tu cambio"
git push -u origin nombre-de-tu-rama
```

Después abre un **Pull Request** en GitHub para que el grupo lo revise antes de unirlo a `main`.

---

## 👥 Integrantes

| Nombre | Rol |
|---|---|
| **David Joseph Noriega Castillo** | Desarrollo |
| **Jefferson Estivens Claro Ballesteros** | Desarrollo |

<div align="center">

**Ingeniería de Sistemas · 2026**

⭐ Si te gustó el proyecto, ¡déjanos una estrella!

</div>