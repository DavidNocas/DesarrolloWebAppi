"""DomiSmart - app web que usa las clases de prototipo_domicilios.py (sin modificarlas)."""
from datetime import datetime
from flask import Flask, redirect, render_template_string, request, session, url_for

from prototipo_domicilios import (
    AsignadorInteligente, Cliente, Conductor, Pedido, Ruta,
)

app = Flask(__name__)
app.secret_key = "domismart-demo"  # solo para la demostración

MENU = {
    1: ("Doble Smash", 28000, "Doble carne, queso cheddar, tocineta y salsa especial."),
    2: ("Smash Bacon", 30000, "Carne smash, tocineta crujiente y queso."),
    3: ("Clásica Smash", 26000, "La clásica con queso, lechuga y tomate."),
    4: ("Papas Francesas", 8000, "Porción de papas fritas."),
}
DOMICILIO = 4000
ZONAS = {  # barrio -> coordenadas (x, y) de la cuadrícula del prototipo
    "Centro": (5, 5),
    "La Primavera": (8, 7),
    "Torcoroma": (3, 8),
    "Las Colinas": (9, 2),
}
ESTADOS = ["Pendiente", "Asignado", "En preparación", "En camino", "Entregado"]

# ---- Estado en memoria (una sola instancia, suficiente para la demo) ----
cliente = Cliente(1, "Valentina Rojas", "3004567890", "Calle 7 # 24-56", (5, 5))
sistema = AsignadorInteligente()
sistema.conductores_disponibles = [
    Conductor(1, "Andrés Torres", "3001112222", (2, 3)),
    Conductor(2, "Pedro Martinez", "3003334444", (7, 6)),
    Conductor(3, "Juan Rodriguez", "3005556666", (9, 3)),
]
PEDIDOS = {}   # id -> {"pedido": Pedido, "items": [...], "total": int, "pago": str, "ruta": Ruta|None, "hora": str}
siguiente_id = [1049]


def carrito():
    return session.setdefault("carrito", {})


def detalle_carrito():
    filas, sub = [], 0
    for k, q in carrito().items():
        n, p, _ = MENU[int(k)]
        filas.append({"id": int(k), "nombre": n, "precio": p, "cant": q})
        sub += p * q
    return filas, sub


def cop(v):
    return "$" + f"{v:,}".replace(",", ".")


app.jinja_env.filters["cop"] = cop


def intentar_asignar(reg):
    """Usa AsignadorInteligente para asignar y crea la Ruta conductor -> cliente."""
    p = reg["pedido"]
    c = sistema.asignar_pedido(p)
    if c is not None:
        reg["ruta"] = Ruta(p.id_pedido, c.ubicacion, p.ubicacion)
        reg["distancia"] = round(reg["ruta"].calcular_distancia(), 2)
        reg["minutos"] = round(reg["ruta"].calcular_tiempo() + 8)  # + preparación
        if p in sistema.pedidos_pendientes:
            sistema.pedidos_pendientes.remove(p)


def asignar_pendientes():
    for reg in PEDIDOS.values():
        if reg["pedido"].estado == "Pendiente":
            intentar_asignar(reg)


BASE = """<!doctype html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>DomiSmart</title>
<style>
:root{--o:#ff4b12;--bg:#f4f4f4;--t:#1c1c1c;--m:#777;--l:#e6e6e6}
*{box-sizing:border-box}body{margin:0;background:#ddd;font-family:Arial,Helvetica,sans-serif;color:var(--t)}
.app{max-width:420px;margin:0 auto;min-height:100vh;background:#fff;position:relative;padding-bottom:84px}
header{padding:16px;display:flex;align-items:center;gap:10px;border-bottom:1px solid var(--l)}
header a.back{text-decoration:none;color:var(--t);font-size:20px}
header h1{font-size:17px;margin:0}.logo{color:var(--o);font-weight:bold;font-size:20px}
.pad{padding:16px}.card{border:1px solid var(--l);border-radius:12px;padding:12px;margin-bottom:12px;display:flex;gap:12px;align-items:center}
.ph{width:64px;height:64px;border-radius:10px;background:#ffd9c9;display:flex;align-items:center;justify-content:center;font-size:30px;flex:none}
.grow{flex:1}.sub{color:var(--m);font-size:13px}.price{color:var(--o);font-weight:bold}
button,.btn{background:var(--o);color:#fff;border:0;border-radius:10px;padding:13px;font-size:15px;font-weight:bold;width:100%;text-align:center;display:block;text-decoration:none;cursor:pointer}
.btn2{background:#fff;color:var(--o);border:1px solid var(--o)}
.plus{width:34px;height:34px;border-radius:50%;padding:0;font-size:20px}
.row{display:flex;justify-content:space-between;padding:6px 0}.tot{font-weight:bold;font-size:17px;border-top:1px solid var(--l);margin-top:6px;padding-top:10px}
input,select{width:100%;padding:12px;border:1px solid var(--l);border-radius:10px;font-size:15px;margin:4px 0 12px;background:#fafafa}
label{font-size:13px;color:var(--m)}.q{display:flex;align-items:center;gap:8px}.q form{display:inline}
.q button{width:30px;height:30px;padding:0;background:#fff;color:var(--t);border:1px solid var(--l)}
nav{position:fixed;bottom:0;left:50%;transform:translateX(-50%);width:100%;max-width:420px;background:#fff;border-top:1px solid var(--l);display:flex}
nav a{flex:1;text-align:center;padding:12px 0;font-size:12px;color:var(--m);text-decoration:none}nav a.on{color:var(--o);font-weight:bold}
.pill{display:inline-block;padding:2px 10px;border-radius:20px;font-size:12px;font-weight:bold;background:#fff1ea;color:var(--o)}
.pill.ok{background:#e6f6ea;color:#1a8f3c}
.steps{list-style:none;padding:0;margin:0}.steps li{padding:10px 0 10px 30px;position:relative;color:var(--m)}
.steps li:before{content:"";position:absolute;left:4px;top:13px;width:14px;height:14px;border-radius:50%;border:2px solid var(--l)}
.steps li.done{color:var(--t)}.steps li.done:before{background:var(--o);border-color:var(--o)}
.eta{background:#fff1ea;border-radius:12px;padding:14px;text-align:center;margin:12px 0}.eta b{font-size:24px;color:var(--o)}
.map{height:120px;border-radius:12px;background:#e8efe8;position:relative;margin-bottom:12px;overflow:hidden}
.dot{position:absolute;width:16px;height:16px;border-radius:50%;transform:translate(-50%,-50%)}
</style></head><body><div class="app">{{ body|safe }}
<nav><a href="{{ url_for('inicio') }}" class="{{ 'on' if tab=='i' }}">🏠<br>Inicio</a>
<a href="{{ url_for('carrito_vista') }}" class="{{ 'on' if tab=='c' }}">🛒<br>Carrito</a>
<a href="{{ url_for('pedidos') }}" class="{{ 'on' if tab=='p' }}">🧾<br>Pedidos</a></nav></div></body></html>"""


def page(body_tpl, tab="", **ctx):
    body = render_template_string(body_tpl, **ctx)
    return render_template_string(BASE, body=body, tab=tab)


@app.route("/")
def inicio():
    n = sum(carrito().values())
    return page("""<header><span class="logo">DomiSmart</span></header><div class="pad">
<div class="sub">📍 {{ c.direccion }} · Ocaña</div><h2 style="margin:6px 0">Burger Lab</h2>
<div class="sub" style="margin-bottom:14px">Favoritos del lugar</div>
{% for id,(n,p,d) in menu.items() %}<div class="card"><div class="ph">🍔</div>
<div class="grow"><b>{{ n }}</b><div class="sub">{{ d }}</div><div class="price">{{ p|cop }}</div></div>
<form method="post" action="{{ url_for('agregar', pid=id) }}"><button class="plus">+</button></form></div>{% endfor %}
{% if n %}<a class="btn" href="{{ url_for('carrito_vista') }}">Ver carrito ({{ n }})</a>{% endif %}</div>""",
        "i", menu=MENU, c=cliente, n=n)


@app.post("/agregar/<int:pid>")
def agregar(pid):
    c = carrito(); c[str(pid)] = c.get(str(pid), 0) + 1; session.modified = True
    return redirect(url_for("inicio"))


@app.post("/cantidad/<int:pid>/<int:delta>")
def cantidad(pid, delta):
    c = carrito(); k = str(pid)
    c[k] = c.get(k, 0) + (1 if delta else -1)
    if c[k] <= 0: del c[k]
    session.modified = True
    return redirect(url_for("carrito_vista"))


@app.route("/carrito")
def carrito_vista():
    filas, sub = detalle_carrito()
    return page("""<header><a class="back" href="{{ url_for('inicio') }}">‹</a><h1>Tu carrito</h1></header><div class="pad">
{% for f in filas %}<div class="card"><div class="ph">🍔</div><div class="grow"><b>{{ f.nombre }}</b><div class="price">{{ f.precio|cop }}</div></div>
<div class="q"><form method="post" action="{{ url_for('cantidad',pid=f.id,delta=0) }}"><button>−</button></form>{{ f.cant }}
<form method="post" action="{{ url_for('cantidad',pid=f.id,delta=1) }}"><button>+</button></form></div></div>
{% else %}<p class="sub">Tu carrito está vacío.</p>{% endfor %}
{% if filas %}<div class="row"><span>Subtotal</span><span>{{ sub|cop }}</span></div>
<div class="row"><span>Domicilio</span><span>{{ dom|cop }}</span></div>
<div class="row tot"><span>Total</span><span>COP {{ (sub+dom)|cop }}</span></div><br>
<a class="btn" href="{{ url_for('direccion') }}">Continuar con la dirección</a>{% endif %}</div>""",
        "c", filas=filas, sub=sub, dom=DOMICILIO)


@app.route("/direccion", methods=["GET", "POST"])
def direccion():
    if request.method == "POST":
        session["zona"] = request.form["zona"]
        session["dir"] = request.form["dir"] or cliente.direccion
        session["ref"] = request.form.get("ref", "")
        return redirect(url_for("pago"))
    return page("""<header><a class="back" href="{{ url_for('carrito_vista') }}">‹</a><h1>¿Dónde lo llevamos?</h1></header>
<form class="pad" method="post"><label>Dirección</label><input name="dir" value="Calle 7 # 24-56" required>
<label>Ciudad</label><input value="Ocaña" disabled>
<label>Barrio / zona</label><select name="zona">{% for z in zonas %}<option>{{ z }}</option>{% endfor %}</select>
<label>Referencia</label><input name="ref" placeholder="Frente al parque"><button>Guardar dirección</button></form>""", "c", zonas=ZONAS)


@app.route("/pago", methods=["GET", "POST"])
def pago():
    filas, sub = detalle_carrito()
    if not filas or "zona" not in session:
        return redirect(url_for("inicio"))
    if request.method == "POST":
        pid = siguiente_id[0]; siguiente_id[0] += 1
        ubic = ZONAS[session["zona"]]
        pedido = Pedido(pid, cliente, session["dir"], datetime.now().strftime("%d/%m/%Y"), ubic)
        pedido.registrar_pedido()
        sistema.pedidos_pendientes.append(pedido)
        reg = {"pedido": pedido, "lineas": filas, "total": sub + DOMICILIO, "pago": request.form["pago"],
               "ruta": None, "hora": datetime.now().strftime("%I:%M %p"), "distancia": 0, "minutos": 0}
        PEDIDOS[pid] = reg
        intentar_asignar(reg)
        session["carrito"] = {}
        return redirect(url_for("seguimiento", pid=pid))
    return page("""<header><a class="back" href="{{ url_for('direccion') }}">‹</a><h1>Revisa y paga</h1></header>
<form class="pad" method="post"><b>Método de pago</b><br><br>
{% for m in ['Tarjeta de crédito','Transferencia','Efectivo'] %}<label style="display:block;padding:12px;border:1px solid var(--l);border-radius:10px;margin-bottom:8px;color:var(--t);font-size:15px">
<input type="radio" name="pago" value="{{ m }}" style="width:auto;margin:0 8px 0 0" {{ 'checked' if m=='Efectivo' }}>{{ m }}</label>{% endfor %}
<b>Resumen del pedido</b>{% for f in filas %}<div class="row"><span>{{ f.cant }} × {{ f.nombre }}</span><span>{{ (f.precio*f.cant)|cop }}</span></div>{% endfor %}
<div class="row"><span>Domicilio</span><span>{{ dom|cop }}</span></div>
<div class="row tot"><span>Total</span><span>COP {{ (sub+dom)|cop }}</span></div><br>
<button>Pagar {{ (sub+dom)|cop }} COP</button></form>""", "c", filas=filas, sub=sub, dom=DOMICILIO)


@app.route("/pedido/<int:pid>")
def seguimiento(pid):
    reg = PEDIDOS[pid]; p = reg["pedido"]
    idx = ESTADOS.index(p.consultar_estado())
    c = p.conductor
    return page("""<header><a class="back" href="{{ url_for('pedidos') }}">‹</a><h1>Pedido #{{ p.id_pedido }}</h1></header><div class="pad">
{% if p.estado=='Entregado' %}<h2>¡Tu pedido ya está contigo!</h2><p class="sub">Gracias por preferir DomiSmart.</p>
{% elif p.estado=='Pendiente' %}<h2>Buscando conductor…</h2><p class="sub">No hay conductores libres. Te asignaremos el primero que se desocupe.</p>
{% else %}<h2>¡Listo, {{ p.cliente.nombre.split()[0] }}! Ya estamos en ello.</h2>
<div class="eta">Tiempo estimado de entrega<br><b>{{ r.minutos }} min</b><div class="sub">Distancia del conductor: {{ r.distancia }} km</div></div>{% endif %}
{% if c %}<div class="card"><div class="ph">🛵</div><div class="grow"><b>{{ c.nombre }}</b><div class="sub">Tu domiciliario · 📞 {{ c.telefono }}</div></div></div>{% endif %}
<ul class="steps">{% for e in estados[1:] %}<li class="{{ 'done' if loop.index <= idx }}">{{ e }}</li>{% endfor %}</ul>
<div class="card" style="display:block">{% for f in r.lineas %}<div class="row"><span>{{ f.cant }} × {{ f.nombre }}</span><span>{{ (f.precio*f.cant)|cop }}</span></div>{% endfor %}
<div class="row tot"><span>Total ({{ r.pago }})</span><span>{{ r.total|cop }}</span></div></div>
{% if p.estado not in ['Entregado','Pendiente'] %}<form method="post" action="{{ url_for('avanzar', pid=p.id_pedido) }}"><button class="btn2" style="background:#fff;color:var(--o);border:1px solid var(--o)">Simular siguiente estado</button></form>{% endif %}
</div>""", "p", p=p, r=reg, c=c, idx=idx, estados=ESTADOS)


@app.post("/avanzar/<int:pid>")
def avanzar(pid):
    p = PEDIDOS[pid]["pedido"]
    i = ESTADOS.index(p.consultar_estado())
    if 1 <= i < len(ESTADOS) - 1:
        p.actualizar_estado(ESTADOS[i + 1])
        if p.estado == "Entregado" and p.conductor:
            p.conductor.cambiar_disponibilidad(True)
            p.conductor.actualizar_ubicacion(p.ubicacion)
            asignar_pendientes()
    return redirect(url_for("seguimiento", pid=pid))


@app.route("/pedidos")
def pedidos():
    return page("""<header><h1>Mis pedidos</h1></header><div class="pad">
{% for id,r in pedidos|dictsort|reverse %}<a href="{{ url_for('seguimiento',pid=id) }}" style="text-decoration:none;color:inherit">
<div class="card"><div class="grow"><b>#{{ id }}</b> <span class="pill {{ 'ok' if r.pedido.estado=='Entregado' }}">{{ r.pedido.estado }}</span>
<div class="sub">{{ r.hora }} · {{ r.lineas|length }} producto(s)</div></div><b>{{ r.total|cop }}</b></div></a>
{% else %}<p class="sub">Aún no tienes pedidos.</p>{% endfor %}
<a class="btn" href="{{ url_for('inicio') }}">Realizar nuevo pedido</a>
<br><div class="sub">Conductores libres: {{ libres }} de {{ total }}</div></div>""",
        "p", pedidos=PEDIDOS, libres=len(sistema.buscar_conductor_disponible()), total=len(sistema.conductores_disponibles))


if __name__ == "__main__":
    app.run(debug=True)
