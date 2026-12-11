#!/usr/bin/env python3
"""Genera las fichas de vivienda de Méndez Núñez Homes (vivienda-01.html … vivienda-13.html).

Uso:  python3 _fuente/generar_fichas.py   (desde la raíz del repositorio)

Para publicar un precio, rellena "precio" en la vivienda (p. ej. "189.000 €") y vuelve a ejecutar.
Datos y superficies: dossier de venta de Méndez Núñez Homes (sept. 2026), proyecto básico.
"""
import html, os, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEL = "+34690753472"; TEL_TXT = "+34 690 753 472"; EMAIL = "info@aureasherry.com"; WA = "34690753472"

V = [
 dict(n=1, planta="Baja", banos=2, extras=["Vestidor"], util="62,99", priv="75,03", tot="89,94", plaza=11,
      rooms=[("Salón-cocina","21,61"),("Dormitorio 1","10,87"),("Dormitorio 2 (principal)","14,71"),("Baño 1","3,48"),("Baño 2","3,60")],
      titular="Esquina en planta baja, con vestidor",
      desc=["Vivienda de esquina en planta baja, junto al vestíbulo de entrada del edificio. Es la de mayor superficie construida de su planta y cuenta con el dormitorio principal más amplio de toda la promoción: 14,71 m², con vestidor.",
            "La zona de día se resuelve con un salón-cocina integrado de 21,61 m², y la de noche con dos dormitorios y dos baños completos, uno de ellos junto al dormitorio principal."],
      puntos=["Dormitorio principal de 14,71 m², el mayor de la promoción","Vestidor","Dos baños completos","Acceso inmediato desde el vestíbulo, sin escalones"],
      perfil="Para quien busca la vivienda más completa de la planta baja: comodidad de acceso y un dormitorio principal de verdad."),
 dict(n=2, planta="Baja", banos=2, extras=[], util="52,60", priv="61,55", tot="73,78", plaza=1,
      rooms=[("Salón-cocina","24,09"),("Dormitorio 1","9,75"),("Dormitorio 2","11,74"),("Baño 1","3,12"),("Baño 2","3,90")],
      titular="Exterior a C/ Álamos, salón con doble ventana",
      desc=["Vivienda exterior en planta baja, con fachada a la calle Álamos. Su salón-cocina de 24,09 m² se abre a la calle con doble hueco, lo que llena de luz natural la zona de día.",
            "Dos dormitorios de 9,75 y 11,74 m² y dos baños completos completan una distribución equilibrada, sin pasillos innecesarios."],
      puntos=["Salón-cocina de 24,09 m² con doble hueco a calle","Fachada a C/ Álamos","Dos baños completos","Distribución sin metros perdidos"],
      perfil="Una vivienda luminosa y equilibrada, muy adecuada como primera vivienda o para alquiler de larga estancia."),
 dict(n=3, planta="Baja", banos=2, extras=[], util="49,35", priv="59,66", tot="71,51", plaza=13,
      rooms=[("Salón-cocina","22,61"),("Dormitorio 1","9,75"),("Dormitorio 2","9,97"),("Baño 1","3,12"),("Baño 2","3,90")],
      titular="Compacta, con acceso directo desde el patio",
      desc=["Vivienda de planta baja con acceso directo desde el patio interior ajardinado del edificio, un espacio tranquilo y protegido de la calle.",
            "Distribución compacta y muy bien aprovechada: salón-cocina de 22,61 m², dos dormitorios y dos baños completos en 49,35 m² útiles."],
      puntos=["Acceso directo desde el patio interior","Dos dormitorios y dos baños","Salón-cocina de 22,61 m²","Superficie muy eficiente"],
      perfil="Dos baños en una superficie contenida: un formato con muy buena salida en alquiler y fácil de mantener."),
 dict(n=4, planta="Baja", banos=1, extras=["Recibidor"], util="55,31", priv="68,46", tot="82,06", plaza=9,
      rooms=[("Salón-cocina","24,27"),("Dormitorio 1","10,29"),("Dormitorio 2","10,28"),("Baño","3,99")],
      titular="Recibidor independiente y zonas bien separadas",
      desc=["Una distribución pensada para separar ambientes: recibidor independiente y dormitorios alejados del salón, de modo que la zona de noche queda resguardada de la actividad del día.",
            "Salón-cocina de 24,27 m², dos dormitorios prácticamente iguales (10,29 y 10,28 m²) y un baño completo. Con 68,46 m² construidos privativos, es la de mayor superficie construida de su tipología."],
      puntos=["Recibidor independiente","Zona de noche separada del salón","Salón-cocina de 24,27 m²","Dos dormitorios equivalentes"],
      perfil="Ideal para quien valora la privacidad entre zonas, o para compartir vivienda con dos dormitorios de igual tamaño."),
 dict(n=5, planta="Baja", banos=2, extras=[], util="63,62", priv="73,38", tot="87,96", plaza=5,
      rooms=[("Salón-cocina","34,73"),("Dormitorio 1","9,75"),("Dormitorio 2","11,64"),("Baño 1","3,60"),("Baño 2","3,90")],
      titular="El salón más grande de la promoción",
      desc=["Su gran baza es el salón-cocina de 34,73 m², el más amplio de todo el edificio, orientado al patio interior de manzana: una zona de día generosa para cocinar, comer y recibir.",
            "Con 63,62 m² útiles es la vivienda de mayor superficie útil de la promoción. Dos dormitorios de 9,75 y 11,64 m² y dos baños completos."],
      puntos=["Salón-cocina de 34,73 m², el mayor del edificio","La mayor superficie útil: 63,62 m²","Orientada al patio interior de manzana","Dos baños completos"],
      perfil="Para quien hace vida en casa y quiere una zona de día amplia, lejos del ruido de la calle."),
 dict(n=6, planta="Baja", banos=2, extras=[], util="51,59", priv="60,04", tot="71,97", plaza=6,
      rooms=[("Salón-cocina","23,16"),("Dormitorio 1","9,75"),("Dormitorio 2","11,64"),("Baño 1","3,12"),("Baño 2","3,90")],
      titular="Salón abierto al patio, dos baños",
      desc=["Vivienda de dos dormitorios y dos baños en planta baja, con un salón-cocina de 23,16 m² abierto al patio interior.",
            "Dormitorios de 9,75 y 11,64 m² y 51,59 m² útiles bien resueltos, con la comodidad de una planta baja y el ascensor a un paso para bajar al garaje o subir a la piscina."],
      puntos=["Salón-cocina de 23,16 m² abierto al patio","Dos dormitorios y dos baños","Planta baja, sin escalones"],
      perfil="Práctica y tranquila: igual de adecuada para vivir que para invertir."),
 dict(n=7, planta="Primera", banos=2, extras=["Vestidor"], util="62,99", priv="75,03", tot="89,94", plaza=7,
      rooms=[("Salón-cocina","21,61"),("Dormitorio 1","10,87"),("Dormitorio 2 (principal)","14,71"),("Baño 1","3,48"),("Baño 2","3,60")],
      titular="Esquina en planta primera, con vestidor y balcones",
      desc=["La versión en altura de la vivienda 01: la misma distribución de esquina, con acceso desde el vestíbulo de planta y balcones a la calle Méndez Núñez.",
            "Dormitorio principal de 14,71 m² con vestidor, segundo dormitorio de 10,87 m², salón-cocina de 21,61 m² y dos baños completos. Con 75,03 m² construidos privativos, está entre las mayores del edificio."],
      puntos=["Balcones a C/ Méndez Núñez","Dormitorio principal de 14,71 m² con vestidor","Dos baños completos","Entre las mayores del edificio"],
      perfil="Para quien busca amplitud con la privacidad de una planta alta y balcones a la calle."),
 dict(n=8, planta="Primera", banos=2, extras=[], util="58,95", priv="71,20", tot="85,35", plaza=8,
      rooms=[("Salón-cocina","28,90"),("Dormitorio 1","12,50"),("Dormitorio 2","10,15"),("Baño 1","3,80"),("Baño 2","3,60")],
      titular="Vivienda en L, con salón de 28,90 m²",
      desc=["Vivienda en L, una de las mayores de la promoción. Su salón-cocina de 28,90 m² se prolonga en un ala propia, lo que permite separar con naturalidad cocina, comedor y estar.",
            "Dormitorio principal de 12,50 m², segundo dormitorio de 10,15 m² y dos baños completos, en planta primera."],
      puntos=["Salón-cocina en L de 28,90 m²","Dormitorio principal de 12,50 m²","Dos baños completos","Planta primera"],
      perfil="Para quien quiere un salón con carácter y ambientes bien diferenciados."),
 dict(n=9, planta="Primera", banos=2, extras=[], util="49,35", priv="59,66", tot="71,51", plaza=2,
      rooms=[("Salón-cocina","22,61"),("Dormitorio 1","9,75"),("Dormitorio 2","9,97"),("Baño 1","3,12"),("Baño 2","3,90")],
      titular="Balcones a fachada, distribución eficiente",
      desc=["Vivienda de dos dormitorios y dos baños en planta primera, con balcones a fachada.",
            "Superficie contenida y distribución eficiente: salón-cocina de 22,61 m² y dormitorios de 9,75 y 9,97 m² en 49,35 m² útiles, sin metros desaprovechados."],
      puntos=["Balcones a la calle","Dos dormitorios y dos baños","Salón-cocina de 22,61 m²","Formato muy eficiente"],
      perfil="Excelente relación entre superficie y prestaciones, muy indicada para inversión o primera vivienda."),
 dict(n=10, planta="Primera", banos=1, extras=["Recibidor"], util="55,31", priv="68,46", tot="82,06", plaza=10,
      rooms=[("Salón-cocina","24,27"),("Dormitorio 1","10,29"),("Dormitorio 2","10,28"),("Baño","3,99")],
      titular="Recibidor independiente, en planta primera",
      desc=["Réplica en planta primera de la vivienda 04: recibidor independiente y dos dormitorios separados del salón, para una zona de noche resguardada.",
            "Salón-cocina de 24,27 m², dormitorios de 10,29 y 10,28 m² y baño completo, en 68,46 m² construidos privativos."],
      puntos=["Recibidor independiente","Zona de noche separada","Salón-cocina de 24,27 m²","Planta primera"],
      perfil="Una distribución clásica y muy funcional, con la privacidad añadida de una planta alta."),
 dict(n=11, planta="Primera", banos=2, extras=[], util="51,57", priv="62,24", tot="74,61", plaza=3,
      rooms=[("Salón-cocina","23,16"),("Dormitorio 1","9,75"),("Dormitorio 2","11,64"),("Baño 1","3,12"),("Baño 2","3,90")],
      titular="Acceso por la galería, balcones a C/ Álamos",
      desc=["Vivienda con acceso desde la galería-pasarela que recorre el patio interior y balcones a la calle Álamos: luz por los dos lados.",
            "Dos dormitorios de 9,75 y 11,64 m², dos baños completos y salón-cocina de 23,16 m²."],
      puntos=["Balcones a C/ Álamos","Acceso desde la galería sobre el patio","Dos baños completos"],
      perfil="Una vivienda con mucho carácter andaluz: galería, patio y balcón a la calle."),
 dict(n=12, planta="Primera", banos=2, extras=[], util="51,57", priv="59,90", tot="71,80", plaza=4,
      rooms=[("Salón-cocina","23,16"),("Dormitorio 1","9,75"),("Dormitorio 2","11,64"),("Baño 1","3,12"),("Baño 2","3,90")],
      titular="Cuerpo norte de la planta primera, balcones a C/ Álamos",
      desc=["Situada en el cuerpo norte de la planta primera, con balcones a la calle Álamos.",
            "Dos dormitorios de 9,75 y 11,64 m², dos baños completos y salón-cocina de 23,16 m², en 51,57 m² útiles."],
      puntos=["Balcones a C/ Álamos","Dos dormitorios y dos baños","Salón-cocina de 23,16 m²"],
      perfil="Equilibrada y bien distribuida, pensada tanto para vivir como para alquilar."),
 dict(n=13, planta="Primera", banos=2, extras=[], util="51,57", priv="60,04", tot="71,97", plaza=12,
      rooms=[("Salón-cocina","23,16"),("Dormitorio 1","9,75"),("Dormitorio 2","11,64"),("Baño 1","3,12"),("Baño 2","3,90")],
      titular="Junto al vestíbulo de planta, balcones a C/ Álamos",
      desc=["Vivienda junto al vestíbulo de la planta primera, a un paso del ascensor, con balcones a la calle Álamos.",
            "Dos dormitorios de 9,75 y 11,64 m², dos baños completos y salón-cocina de 23,16 m², en 51,57 m² útiles."],
      puntos=["Balcones a C/ Álamos","Junto al ascensor","Dos baños completos"],
      perfil="Comodidad de acceso en planta alta: muy práctica para el día a día."),
]
for v in V:
    v.setdefault("precio", None); v.setdefault("piloto", False); v.setdefault("cocina", False)

RENDERS = [("salon","Salón-cocina"),("salon-2","Salón-cocina, otra vista"),("dormitorio","Dormitorio principal"),("dormitorio-2","Segundo dormitorio"),("bano","Baño")]
CERCA = [("Estación de tren y autobuses","de Jerez"),("Colegio Salesianos",""),("Centro de salud",""),("Zona del Minotauro",""),("Comercio de proximidad","y centro histórico")]
FOTOS = [("84e73be7-2225-4575-9aee-5f8a63ff6dce","Esquina del edificio"),("70cd2469-335d-41c4-b9d4-9afe090f923b","Piscina en la cubierta"),("8d43e0c1-e33b-4377-a22a-9501bdbcc503","Patio interior y galería")]

def e(s): return html.escape(s, quote=True)
def nn(n): return f"{n:02d}"

CSS = """
:root{--bg:#F7F5F0;--ink:#141414;--mute:#6f6a62;--line:#e4dfd5;--gold:#B8914A;--card:#fff;--dark:#121212;--sand:#EFE9DD}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{font-family:'Inter',sans-serif;background:var(--bg);color:var(--ink);line-height:1.6;-webkit-font-smoothing:antialiased}
h1,h2,h3{font-family:'Fraunces',serif;font-weight:300;letter-spacing:-.02em;line-height:1.08}
a{color:inherit;text-decoration:none}
img{display:block;max-width:100%}
.wrap{max-width:1260px;margin:auto;padding:0 32px}
.eyebrow{font-size:.72rem;letter-spacing:.22em;text-transform:uppercase;color:var(--mute);font-weight:500}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;padding:15px 26px;border-radius:100px;font-size:.9rem;font-weight:500;transition:.25s;cursor:pointer;border:1px solid var(--ink);background:transparent;color:var(--ink);font-family:inherit}
.btn-p{background:var(--ink);color:#fff}.btn-p:hover{background:var(--gold);border-color:var(--gold)}
.btn:not(.btn-p):hover{background:var(--ink);color:#fff}
nav{position:fixed;inset:0 0 auto 0;z-index:50;background:rgba(247,245,240,.92);backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}
.nav-in{display:flex;justify-content:space-between;align-items:center;height:74px}
.logo{font-family:'Fraunces',serif;font-size:1.45rem;font-weight:500;display:flex;align-items:center;gap:12px}
.brand{display:flex;flex-direction:column;align-items:center;line-height:1;font-family:"Cinzel",serif;font-weight:500;background:linear-gradient(180deg,#E8C877,#B8862F);-webkit-background-clip:text;background-clip:text;color:transparent}
.brand b{font-weight:500;font-size:1.15rem;letter-spacing:.04em}.brand small{font-size:.5rem;letter-spacing:.42em;margin-top:4px}
.navr{display:flex;gap:26px;align-items:center;font-size:.88rem}
.navr a.l{color:var(--mute)}.navr a.l:hover{color:var(--gold)}
.navr .btn{padding:10px 20px;font-size:.85rem}
main{padding-top:74px}
.crumbs{font-size:.8rem;color:var(--mute);padding:28px 0 0}
.crumbs a:hover{color:var(--gold)}
.crumbs span{margin:0 8px;opacity:.5}
.head{display:grid;grid-template-columns:1fr 380px;gap:56px;align-items:end;padding:34px 0 40px;border-bottom:1px solid var(--line)}
.head .num{font-family:'Fraunces',serif;font-size:clamp(4.5rem,10vw,8rem);line-height:.9;font-weight:300}
.head h1{font-size:clamp(1.7rem,3.4vw,2.6rem);margin:14px 0 18px;max-width:700px}
.tags{display:flex;flex-wrap:wrap;gap:8px}
.tags li{list-style:none;font-size:.74rem;letter-spacing:.12em;text-transform:uppercase;padding:8px 14px;border:1px solid var(--line);border-radius:100px;background:#fff}
.tags li.k{background:var(--ink);color:#fff;border-color:var(--ink)}
.price{background:#fff;border:1px solid var(--line);border-radius:22px;padding:28px}
.price .lbl{font-size:.7rem;letter-spacing:.2em;text-transform:uppercase;color:var(--mute)}
.price .val{font-family:'Fraunces',serif;font-size:2.3rem;margin:6px 0 4px;line-height:1.1}
.price .val.soon{color:var(--gold);font-style:italic}
.price p{font-size:.85rem;color:var(--mute);margin-bottom:18px}
.price .btns{display:grid;gap:10px}
.price .btn{width:100%}
.price .dates{margin-top:16px;padding-top:14px;border-top:1px solid var(--line);font-size:.8rem;color:var(--mute);display:grid;gap:4px}
.price .dates b{color:var(--ink);font-weight:500}
section{padding:70px 0}
.plan{display:grid;grid-template-columns:1.45fr 1fr;gap:48px;align-items:start}
.plan figure{background:#fff;border:1px solid var(--line);border-radius:22px;padding:22px;cursor:zoom-in}
.plan figure img{width:100%;aspect-ratio:1590/1110;object-fit:contain}
.plan figcaption{font-size:.7rem;letter-spacing:.16em;text-transform:uppercase;color:var(--gold);margin-top:14px}
.sup h2,.blk h2{font-size:clamp(1.7rem,3vw,2.3rem);margin:10px 0 22px}
.sup table{width:100%;border-collapse:collapse;font-size:.95rem}
.sup td{padding:12px 0;border-bottom:1px solid var(--line)}
.sup td:last-child{text-align:right;font-variant-numeric:tabular-nums}
.sup tr.t td{border-bottom:0;padding-top:16px}
.sup tr.t1 td{border-top:1px solid var(--ink)}
.sup tr.big td{font-weight:600}
.sup .inc{margin-top:26px;background:var(--sand);border-radius:18px;padding:22px 24px;font-size:.9rem}
.sup .inc b{display:block;font-family:'Fraunces',serif;font-weight:400;font-size:1.15rem;margin-bottom:8px}
.sup .inc li{list-style:none;padding:5px 0 5px 22px;position:relative;color:#3b3833}
.sup .inc li::before{content:"";position:absolute;left:2px;top:13px;width:8px;height:8px;border-radius:50%;background:var(--gold)}
.desc{display:grid;grid-template-columns:1.2fr 1fr;gap:56px}
.desc .txt p{font-size:1.08rem;color:#2c2a26;margin-bottom:16px;max-width:640px}
.desc .pts{background:#fff;border:1px solid var(--line);border-radius:22px;padding:30px}
.desc .pts h3{font-size:1.3rem;font-weight:400;margin-bottom:12px}
.desc .pts li{list-style:none;padding:11px 0 11px 30px;border-bottom:1px solid var(--line);position:relative;font-size:.95rem}
.desc .pts li:last-child{border:0}
.desc .pts li::before{content:"✓";position:absolute;left:0;top:10px;color:var(--gold);font-weight:600}
.perfil{margin-top:20px;padding-left:18px;border-left:2px solid var(--gold);font-family:'Fraunces',serif;font-style:italic;font-size:1.15rem;color:#3b3833}
.ubi{background:var(--dark);color:#f1eee7;border-radius:28px;padding:60px;display:grid;grid-template-columns:1.1fr 1fr;gap:56px}
.ubi .eyebrow{color:#bdb6a8}
.ubi h2{font-size:clamp(1.9rem,3.4vw,2.7rem);margin:12px 0 18px}
.ubi p{color:#cfc9bd;margin-bottom:14px}
.ubi .min{display:flex;align-items:baseline;gap:12px;border-top:1px solid #333;border-bottom:1px solid #333;padding:18px 0;margin-bottom:18px}
.ubi .min b{font-family:'Fraunces',serif;font-weight:300;font-size:3.4rem;line-height:1}
.ubi .min span{font-size:.72rem;letter-spacing:.18em;text-transform:uppercase;color:#bdb6a8}
.ubi li{list-style:none;padding:10px 0;border-bottom:1px solid #2a2a2a;font-size:.98rem}
.ubi li b{font-weight:600}
.fotos{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:26px}
.fotos a{position:relative;border-radius:16px;overflow:hidden;display:block}
.fotos img{aspect-ratio:4/3;object-fit:cover;width:100%;transition:transform .6s}
.fotos a:hover img{transform:scale(1.04)}
.fotos span{position:absolute;left:12px;top:12px;background:rgba(0,0,0,.6);color:#fff;font-size:.66rem;font-weight:600;letter-spacing:.12em;text-transform:uppercase;padding:6px 11px;border-radius:100px}
.fotos span::before{content:"";display:inline-block;width:7px;height:7px;border-radius:50%;background:#E9CF98;margin-right:7px;vertical-align:1px}
.as{display:grid;grid-template-columns:repeat(4,1fr);gap:20px;margin-top:30px}
.as div{border-top:1px solid var(--ink);padding-top:18px}
.as h3{font-size:1.25rem;font-weight:400;margin-bottom:6px}
.as p{color:var(--mute);font-size:.9rem}
.cta{background:var(--sand);border-radius:28px;padding:56px;display:grid;grid-template-columns:1.2fr 1fr;gap:48px;align-items:center}
.cta h2{font-size:clamp(1.9rem,3.4vw,2.8rem);margin:12px 0 14px}
.cta p{color:var(--mute)}
.cta .contact{display:grid;gap:10px}
.cta .contact a{background:#fff;border-radius:14px;padding:16px 20px;display:flex;justify-content:space-between;align-items:center;transition:.2s}
.cta .contact a:hover{background:var(--ink);color:#fff}
.cta .contact span{color:var(--mute);font-size:.85rem}
.cta .contact a:hover span{color:#bdb6a8}
.pn{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;padding:30px 0 0;border-top:1px solid var(--line);margin-top:60px}
.pn a{font-size:.9rem;color:var(--mute)}.pn a:hover{color:var(--gold)}
.pn a b{color:var(--ink);font-weight:500}
.rd-intro{color:var(--mute);max-width:720px;margin-top:12px;font-size:1rem}
.rds{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:26px}
.rd{position:relative;margin:0;border-radius:18px;overflow:hidden;cursor:zoom-in;background:#ddd}
.rd img{width:100%;height:100%;aspect-ratio:3/2;object-fit:cover;transition:transform .6s}
.rd:hover img{transform:scale(1.03)}
.rd.big{grid-column:1/-1}
.rd.big img{aspect-ratio:21/10}
.rd figcaption{position:absolute;left:14px;bottom:14px;background:rgba(0,0,0,.6);color:#fff;font-size:.72rem;padding:7px 13px;border-radius:100px;backdrop-filter:blur(6px)}
.rd figcaption b{font-weight:600}
.lb{position:fixed;inset:0;background:rgba(0,0,0,.9);display:none;place-items:center;z-index:100;padding:24px;cursor:zoom-out}
.lb.open{display:grid}
.lb img{max-height:90vh;max-width:96vw;background:#fff;border-radius:12px;padding:12px}
footer{border-top:1px solid var(--line);padding:46px 0 34px;margin-top:70px}
.foot{display:flex;justify-content:space-between;gap:30px;flex-wrap:wrap;align-items:center}
.legal{margin-top:24px;font-size:.72rem;color:var(--mute);line-height:1.7}
@media(max-width:1000px){
  .navr a.l{display:none}
  .head,.plan,.desc,.ubi,.cta{grid-template-columns:1fr;gap:32px}
  .ubi,.cta{padding:36px 24px}
  .as{grid-template-columns:1fr 1fr}
  section{padding:50px 0}
}
@media(max-width:600px){.rds{grid-template-columns:1fr}.rd.big img{aspect-ratio:3/2}.wrap{padding:0 20px}.fotos{grid-template-columns:1fr 1fr}.fotos a:last-child{display:none}.as{grid-template-columns:1fr}.plan figure{padding:12px}}
"""

def wa(n): return "https://wa.me/%s?text=%s" % (WA, urllib.parse.quote(f"Hola, me interesa la vivienda {nn(n)} de Méndez Núñez Homes. ¿Me podéis informar?"))

def page(v):
    n = v["n"]; prev_ = V[(n-2) % 13]; next_ = V[n % 13]
    tags = [f'<li class="k">Planta {v["planta"].lower()}</li>', '<li>2 dormitorios</li>', f'<li>{v["banos"]} baño{"s" if v["banos"]>1 else ""}</li>']
    tags += [f'<li>{e(x)}</li>' for x in v["extras"]] + ['<li>Garaje + trastero</li>']
    if v["piloto"]: tags.insert(0, '<li class="k" style="background:var(--gold);border-color:var(--gold)">Piso piloto</li>')
    if v["cocina"]: tags.append('<li>Cocina incluida</li>')
    rooms = "".join(f'<tr><td>{e(a)}</td><td>{b} m²</td></tr>' for a,b in v["rooms"])
    precio = (f'<div class="val">{e(v["precio"])}</div><p>Precio sin IVA ni gastos. Plaza de garaje y trastero incluidos.</p>' if v["precio"]
              else '<div class="val soon">Próximamente</div><p>Estamos cerrando el cuadro de precios. Escríbenos y te lo enviamos en cuanto esté disponible, antes de publicarlo.</p>')
    desc = "".join(f"<p>{e(p)}</p>" for p in v["desc"])
    pts = "".join(f"<li>{e(p)}</li>" for p in v["puntos"])
    cerca = "".join(f"<li><b>{e(a)}</b> {e(b)}</li>" for a,b in CERCA)
    fotos = "".join(f'<a href="mendez-nunez.html#fotos"><img src="{f}.jpeg" alt="Fotografía real de Méndez Núñez Homes: {e(a).lower()}" loading="lazy"><span>Foto real</span></a>' for f,a in FOTOS)
    rends = [(k, lbl) for k, lbl in RENDERS if os.path.exists(os.path.join(ROOT, "renders", f"vivienda-{nn(n)}-{k}.jpg"))]
    galeria = ""
    if rends:
        figs = "".join(f'<figure class="rd{" big" if i==0 and len(rends)%2 else ""}"><img src="renders/vivienda-{nn(n)}-{k}.jpg" alt="Infografía de {e(lbl).lower()} amueblado de la vivienda {nn(n)}" loading="lazy"><figcaption><b>{e(lbl)}</b> · infografía con amueblamiento orientativo</figcaption></figure>' for i,(k,lbl) in enumerate(rends))
        nota = ("Infografías generadas por ordenador a partir del plano de la vivienda, orientativas y no contractuales. El mobiliario, la decoración, la iluminación decorativa y las plantas no están incluidos en la compraventa"
                + (" (en esta vivienda sí se incluye la cocina amueblada y equipada)." if v["cocina"] else "; se muestran solo para ilustrar la capacidad de cada estancia."))
        galeria = f"""<section style="padding-top:0">
  <div class="wrap">
    <div class="eyebrow">Así podría vivirse</div>
    <div class="blk"><h2 style="font-size:clamp(1.7rem,3vw,2.3rem);margin:10px 0 0">La vivienda {nn(n)}, amueblada</h2></div>
    <p class="rd-intro">Estas infografías son orientativas: sirven para que veas cómo podrían decorarse y amueblarse los espacios de la vivienda, teniendo en cuenta sus dimensiones reales.</p>
    <div class="rds">{figs}</div>
    <p class="note" style="font-size:.75rem;color:var(--mute);margin-top:12px">{nota}</p>
  </div>
</section>
"""
    meta = f'Vivienda {nn(n)} de Méndez Núñez Homes, residencial boutique de solo 13 viviendas: planta {v["planta"].lower()}, 2 dormitorios, {v["banos"]} baño{"s" if v["banos"]>1 else ""}, {v["util"]} m² útiles, garaje y trastero. Obra nueva en el centro de Jerez. Plano y superficies.'
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="favicon.png">
<title>Vivienda {nn(n)} · Méndez Núñez Homes · Obra nueva en Jerez · Aurea Sherry</title>
<meta name="description" content="{e(meta)}">
<meta property="og:title" content="Vivienda {nn(n)} · Méndez Núñez Homes">
<meta property="og:description" content="{e(meta)}">
<meta property="og:image" content="https://aureasherry.com/planos/plano-vivienda-{nn(n)}.jpg">
<link rel="canonical" href="https://aureasherry.com/vivienda-{nn(n)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500&family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,400;0,9..144,500;1,9..144,300&family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<!-- Generado por _fuente/generar_fichas.py: edita los datos allí, no aquí. -->
<nav>
  <div class="wrap nav-in">
    <a href="index.html" class="logo"><img src="logo-as.png" alt="Aurea Sherry" style="height:44px;width:auto"><span class="brand"><b>Aurea Sherry</b><small>INMOBILIARIA</small></span></a>
    <div class="navr">
      <a class="l" href="mendez-nunez.html">La promoción</a>
      <a class="l" href="mendez-nunez.html#viviendas">Todas las viviendas</a>
      <a class="l" href="mendez-nunez.html#fotos">Fotos reales</a>
      <a class="l" href="index.html">Inicio</a>
      <a class="btn btn-p" href="#contacto">Consultar</a>
    </div>
  </div>
</nav>
<main>
<div class="wrap">
  <div class="crumbs"><a href="index.html">Inicio</a><span>/</span><a href="index.html#obra-nueva">Obra nueva</a><span>/</span><a href="mendez-nunez.html">Méndez Núñez Homes</a><span>/</span>Vivienda {nn(n)}</div>
  <header class="head">
    <div>
      <div class="eyebrow">Méndez Núñez Homes · Residencial boutique · Vivienda</div>
      <div class="num">{nn(n)}</div>
      <h1>{e(v["titular"])}</h1>
      <ul class="tags">{"".join(tags)}</ul>
    </div>
    <aside class="price">
      <div class="lbl">Precio</div>
      {precio}
      <div class="btns">
        <a class="btn btn-p" href="{wa(n)}">Consultar por WhatsApp</a>
        <a class="btn" href="tel:{TEL}">Llamar · {TEL_TXT}</a>
      </div>
      <div class="dates"><div>Comercialización: <b>desde diciembre de 2026</b></div><div>Entregas: <b>desde enero de 2027</b></div></div>
    </aside>
  </header>
</div>

<section>
  <div class="wrap plan">
    <figure id="plano"><img src="planos/plano-vivienda-{nn(n)}.jpg" alt="Plano de la vivienda {nn(n)} de Méndez Núñez Homes"><figcaption>Plano orientativo, no contractual · Mobiliario no incluido · Pulsa para ampliar</figcaption></figure>
    <div class="sup">
      <div class="eyebrow">Superficies</div>
      <h2>Estancia por estancia</h2>
      <table>
        {rooms}
        <tr class="t t1"><td>Superficie útil</td><td>{v["util"]} m²</td></tr>
        <tr class="t"><td>Construida privativa</td><td>{v["priv"]} m²</td></tr>
        <tr class="t big"><td>Construida con comunes</td><td>{v["tot"]} m²</td></tr>
      </table>
      <div class="inc"><b>Incluido en la vivienda</b>
        <ul>
          <li>Plaza de garaje nº {v["plaza"]} y trastero nº {v["plaza"]} en planta sótano</li>
          <li>Uso del patio interior, el solárium y la piscina comunitaria en cubierta</li>
          <li>Ascensor adaptado desde el sótano hasta la cubierta</li>
          <li>{"Cocina amueblada y equipada incluida" if v["cocina"] else "Cocina no incluida: puede encargarse a medida y sumarse al precio"}</li>
        </ul>
      </div>
    </div>
  </div>
</section>

{galeria}<section style="padding-top:0">
  <div class="wrap desc">
    <div class="txt">
      <div class="eyebrow">La vivienda</div>
      <div class="blk"><h2>Cómo es la vivienda {nn(n)}</h2></div>
      {desc}
      <p class="perfil">{e(v["perfil"])}</p>
    </div>
    <div class="pts">
      <h3>Lo más destacado</h3>
      <ul>{pts}</ul>
    </div>
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap">
    <div class="ubi">
      <div>
        <div class="eyebrow">Ubicación · C/ Méndez Núñez esquina C/ Álamos</div>
        <h2>En pleno centro de Jerez, y bien conectado con todo</h2>
        <p><b style="color:#fff;font-weight:500">Un residencial boutique de solo 13 vecinos.</b> Un edificio pequeño, sin la masificación de las grandes promociones: zonas comunes tranquilas y una piscina que se comparte entre muy pocos.</p>
        <p>El edificio ocupa la esquina de la calle Méndez Núñez con la calle Álamos, en un barrio residencial consolidado: manzana cerrada, calles tranquilas y todos los servicios de proximidad ya implantados. Céntrico, pero sin las limitaciones de un edificio dentro del conjunto histórico.</p>
        <p>Es el tipo de ubicación que mejor conserva su valor con los años: lo del día a día se hace a pie y, cuando toca salir, se entra y se sale de Jerez con facilidad por las principales vías de acceso. Ni el aislamiento de la periferia, ni el encierro del casco.</p>
      </div>
      <div>
        <div class="min"><b>10 min</b><span>Todo esto, andando</span></div>
        <ul>{cerca}</ul>
      </div>
    </div>
    <div class="fotos">{fotos}</div>
    <p style="font-size:.75rem;color:var(--mute);margin-top:10px">Fotografías reales del edificio, tomadas en diciembre de 2026. <a href="mendez-nunez.html#fotos" style="text-decoration:underline">Ver todas</a></p>
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap">
    <div class="eyebrow">Comercialización exclusiva · Aurea Sherry</div>
    <div class="blk"><h2 style="font-size:clamp(1.7rem,3vw,2.3rem);margin:10px 0 0">Te acompañamos de principio a fin</h2></div>
    <div class="as">
      <div><h3>Visita</h3><p>Te enseñamos el edificio y la vivienda, y resolvemos todas tus dudas sobre el terreno.</p></div>
      <div><h3>Números claros</h3><p>Calculamos contigo el desembolso total, impuestos y gastos incluidos, y la financiación.</p></div>
      <div><h3>Reserva</h3><p>Documentación en regla y condiciones por escrito antes de que firmes nada.</p></div>
      <div><h3>Escritura y llaves</h3><p>Coordinamos notaría, liquidación de impuestos y la entrega de llaves y documentación.</p></div>
    </div>
  </div>
</section>

<section style="padding-top:0" id="contacto">
  <div class="wrap">
    <div class="cta">
      <div>
        <div class="eyebrow">¿Te interesa la vivienda {nn(n)}?</div>
        <h2>Hablemos de tu próximo hogar</h2>
        <p>Te enviamos el precio y la disponibilidad actualizada, y concertamos una visita cuando mejor te venga.</p>
      </div>
      <div class="contact">
        <a href="{wa(n)}"><span>WhatsApp</span>Escríbenos →</a>
        <a href="tel:{TEL}"><span>Teléfono</span>{TEL_TXT}</a>
        <a href="mailto:{EMAIL}?subject={urllib.parse.quote(f'Vivienda {nn(n)} · Méndez Núñez Homes')}"><span>Email</span>{EMAIL}</a>
      </div>
    </div>
    <div class="pn">
      <a href="vivienda-{nn(prev_['n'])}.html">← Vivienda <b>{nn(prev_['n'])}</b> · planta {prev_['planta'].lower()}</a>
      <a href="mendez-nunez.html#viviendas"><b>Ver las 13 viviendas</b></a>
      <a href="vivienda-{nn(next_['n'])}.html">Vivienda <b>{nn(next_['n'])}</b> · planta {next_['planta'].lower()} →</a>
    </div>
  </div>
</section>
</main>

<div class="lb" id="lb"><img id="lbimg" alt="Imagen ampliada de la vivienda"></div>
<footer>
  <div class="wrap">
    <div class="foot">
      <a href="index.html" class="logo"><img src="logo-as.png" alt="Logotipo de Aurea Sherry Inmobiliaria" style="height:36px;width:auto">Aurea Sherry</a>
      <span style="font-family:'Fraunces',serif;font-style:italic;color:var(--mute)">El valor de Jerez, en las mejores manos.</span><a href="mendez-nunez.html" style="color:var(--mute);font-size:.9rem">← Volver a Méndez Núñez Homes</a>
    </div>
    <p class="legal">Documento informativo y publicitario que no constituye oferta contractual vinculante. Planos orientativos y no contractuales; mobiliario no incluido. Superficies procedentes del proyecto básico redactado por Carlos Bernal González (arquitecto nº 7222 COAS) para Marañón de Mantenimiento y Gestión de Edificios S.L.; las superficies definitivas serán las de la escritura de división horizontal. Conforme al Real Decreto 515/1989, el comprador puede consultar la documentación completa de la promoción en las oficinas de comercialización. Precios sin IVA ni gastos salvo que se indique lo contrario. Comercialización exclusiva: Aurea Sherry.</p>
  </div>
</footer>
<script>
const lb=document.getElementById('lb'),li=document.getElementById('lbimg');
document.getElementById('plano').onclick=()=>{{li.src='planos/plano-vivienda-{nn(n)}.jpg';li.alt='Plano de la vivienda {nn(n)}';lb.classList.add('open')}};
document.querySelectorAll('.rd img').forEach(i=>i.parentNode.onclick=()=>{{li.src=i.src;li.alt=i.alt;lb.classList.add('open')}});
lb.onclick=()=>lb.classList.remove('open');
document.addEventListener('keydown',ev=>{{if(ev.key==='Escape')lb.classList.remove('open')}});
</script>
<script src="asistente.js?v=20261211a" defer></script>
<script src="navidad.js?v=20261210b" defer></script>
</body>
</html>
"""

def tarjeta(v):
    n = nn(v["n"]); b = v["banos"]
    pil = '<span class="uc-pil">Piso piloto · cocina incluida</span>' if v["piloto"] else ""
    precio = e(v["precio"]) if v["precio"] else "Precio próximamente"
    return (f'<a class="uc" href="vivienda-{n}.html"><div class="uc-top"><span class="uc-n">{n}</span><span class="uc-pl">Planta {v["planta"].lower()}</span></div>'
            f'<img src="planos/plano-vivienda-{n}.jpg" alt="Plano de la vivienda {n}" loading="lazy">{pil}<div class="uc-t">{e(v["titular"])}</div>'
            f'<div class="uc-d">2 dorm. · {b} baño{"s" if b>1 else ""} · {v["util"]} m² útiles</div>'
            f'<div class="uc-f"><span class="uc-p">{precio}</span><span class="uc-go">Ver ficha →</span></div></a>')

def actualizar_cuadricula():
    p = os.path.join(ROOT, "mendez-nunez.html"); s = open(p, encoding="utf-8").read()
    a, b = s.index("<!--UC-START-->") + len("<!--UC-START-->"), s.index("<!--UC-END-->")
    open(p, "w", encoding="utf-8").write(s[:a] + "".join(tarjeta(v) for v in V) + s[b:])

REALES = ["84e73be7-2225-4575-9aee-5f8a63ff6dce","70cd2469-335d-41c4-b9d4-9afe090f923b","8d43e0c1-e33b-4377-a22a-9501bdbcc503",
          "a2da59f7-f2a6-4453-ab16-982d7fb4081d","54e49e2c-5d34-4f8d-bcc4-afcefdd9da7e","3c6f22a1-7499-4e89-b724-01af66cc2161"]
PLAZAS = [dict(num=14, precio=None)]   # plazas de garaje sueltas que se muestran en «Propiedades seleccionadas»

def actualizar_destacados():
    """Escribe en index.html los datos de las tarjetas de «Propiedades seleccionadas» (entre /*MN-START*/ y /*MN-END*/)."""
    import json
    items = []
    for v in V:
        n = nn(v["n"]); sl = []
        for k, lbl in RENDERS:
            if os.path.exists(os.path.join(ROOT, "renders", f"vivienda-{n}-{k}.jpg")):
                sl.append([f"miniaturas/vivienda-{n}-{k}.jpg", "Infografía · " + lbl.split(",")[0].lower(), "c"])
        sl.append([f"miniaturas/plano-vivienda-{n}.jpg", "Plano de la vivienda", "p"])
        for r in (REALES[v["n"] % 6], REALES[(v["n"] + 3) % 6]):
            sl.append([f"miniaturas/{r}.jpg", "Foto real del edificio", "c"])
        items.append(dict(k="viv", n=n, t=v["titular"], pl=v["planta"], d=2, b=v["banos"], m=v["util"],
                          pr=v["precio"], href=f"vivienda-{n}.html", sl=sl))
    for pz in PLAZAS:
        wa_txt = urllib.parse.quote(f"Hola, me interesa la plaza de garaje nº {pz['num']} de Méndez Núñez Homes. ¿Me podéis informar?")
        items.append(dict(k="plaza", n=str(pz["num"]), t=f"Plaza de garaje nº {pz['num']}", pl="Sótano", d=0, b=0, m="",
                          pr=pz["precio"], href=f"https://wa.me/{WA}?text={wa_txt}",
                          sl=[["miniaturas/plano-sotano-plaza14.jpg", "Plano del sótano · plaza 14", "p"],
                              [f"miniaturas/{REALES[3]}.jpg", "Foto real del edificio", "c"],
                              [f"miniaturas/{REALES[0]}.jpg", "Foto real del edificio", "c"],
                              [f"miniaturas/{REALES[4]}.jpg", "Foto real del edificio", "c"]]))
    p = os.path.join(ROOT, "index.html"); s = open(p, encoding="utf-8").read()
    a, b = s.index("/*MN-START*/") + len("/*MN-START*/"), s.index("/*MN-END*/")
    open(p, "w", encoding="utf-8").write(s[:a] + "const MN=" + json.dumps(items, ensure_ascii=False) + ";" + s[b:])

if __name__ == "__main__":
    actualizar_cuadricula()
    actualizar_destacados()
    for v in V:
        with open(os.path.join(ROOT, f"vivienda-{nn(v['n'])}.html"), "w", encoding="utf-8") as f:
            f.write(page(v))
    print("Generadas", len(V), "fichas y actualizada la cuadrícula de mendez-nunez.html")
