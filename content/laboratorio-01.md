Title: Laboratorio #1: de cero a plazalinux.org, a las trompadas
Date: 2026-12-16 21:00
Slug: laboratorio-01
Category: Bitácora
Status: draft
Summary: Cómo armé el dominio, el sitio, el mail y el laboratorio de Plaza en una semana, con todos los tropiezos incluidos. Para que lo repitas copiando y pegando.

Voy a contar cómo arranqué Plaza, paso por paso y con los tropiezos incluidos. No es un tutorial prolijo de alguien que sabe todo: es la bitácora de un tipo que viene del FTP, que hace diez años militaba en el software libre y que decidió volver a las trompadas. Lo hago así porque, cada vez que lo hice así, terminó bien.

Todo lo que ves en un recuadro gris lo podés copiar con el botón **Copiar**. Esa es la idea: que no tengas que tipear nada.

## La regla de oro

Antes de empezar, una sola regla: **upstream o nada**. No inventé nada que ya exista. Debian, KDE, Calamares, Pelican, Cloudflare, GitHub: todo está hecho por otros, y yo solo lo junto. Si mañana Plaza desaparece, todo lo de abajo sigue vivo.

## Paso 1: el dominio

Compré `plazalinux.org` en Cloudflare Registrar. ¿Por qué ahí? Porque cobran el dominio al precio que lo pagan ellos, sin margen: unos 11 dólares por año. Los otros registradores te lo regalan el primer año y te lo cobran caro en la renovación. El truco de siempre.

Elegí `.org` y no `.com` porque es la casa de los proyectos libres: `debian.org`, `kde.org`. Y no, no hace falta ser una ONG para tener un `.org`.

Lo primero que hay que hacer apenas lo comprás: activar la **renovación automática**. Un dominio vencido lo compra cualquiera.

## Paso 2: GitHub, y mi primer pecado

Creé una organización en GitHub, `plaza-linux`, con mi cuenta personal como dueña. Adentro, un repositorio público llamado `sitio`.

Acá viene mi primer pecado. Subí los archivos arrastrándolos al navegador, miré la página y seguía vacía. ¿Por qué? Porque **vengo del FTP**. En FTP subís el archivo y listo. En Git, subir es solo preparar: lo que guarda de verdad es el **commit**, que es una foto del proyecto con un mensaje que dice qué cambió. Me había olvidado de apretar el botón verde.

Moraleja: sin commit, no pasó nada.

## Paso 3: el sitio, con el motor del blog de Debian

El blog oficial de Debian, *Bits from Debian*, está hecho con **Pelican**: un generador de sitios estáticos en Python. Escribís en Markdown y te arma un sitio en HTML puro. Si les sirve a ellos, me sirve a mí.

La estructura mínima es esta:

```
sitio/
├── content/          ← las entradas, en Markdown
├── pelicanconf.py    ← la configuración
├── publishconf.py    ← la configuración para publicar
└── requirements.txt  ← una sola línea: pelican[markdown]
```

Para probarlo en tu máquina, dentro de la carpeta `sitio`:

```
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
pelican content -l -r
```

Y abrís `http://localhost:8000` en el navegador.

### El hosting: gratis

El sitio vive en **Cloudflare Pages**, que sirve sitios estáticos gratis y sin límite de visitas. Lo conectás al repositorio de GitHub y, cada vez que hacés un commit, arma y publica el sitio solo.

Segundo tropiezo: el asistente nuevo de Cloudflare te lleva a crear un **Worker**, no una Page. Si la dirección del navegador dice `/create/workers`, frená. Arriba hay un enlacito que dice "¿Necesitas usar el flujo de trabajo heredado de Pages? Continúa en Pages". Ese es el camino.

La configuración que funciona:

| Campo | Valor |
| --- | --- |
| Valor prestablecido del marco | Ninguno |
| Comando de compilación | `pelican content -s publishconf.py` |
| Directorio de salida | `output` |
| Variable de entorno | `PYTHON_VERSION` = `3.12` |

Después, en **Dominios personalizados**, agregás tu dominio y Cloudflare hace el resto, incluido el candadito de HTTPS.

## Paso 4: el mail del proyecto

Quería `pablo@plazalinux.org`. Cloudflare tiene **Email Routing**, que es gratis, pero ojo: **no es una casilla**. Solo recibe el mail y lo reenvía a otra dirección. Nada de POP3 ni webmail.

Así quedó armado:

1. **Para recibir:** Email Routing reenvía `pablo@plazalinux.org` al Gmail del proyecto. El *catch-all* lo dejé en "Descartar", para que los bots de spam que prueban direcciones al azar no me llenen la bandeja.
2. **Para enviar:** en Gmail, **Configuración → Cuentas e importación → Enviar correo como**, con estos datos:

| Campo | Valor |
| --- | --- |
| Servidor SMTP | `smtp.gmail.com` |
| Puerto | `587` |
| Usuario | tu dirección de Gmail completa |
| Contraseña | una contraseña de aplicación de Google |
| Seguridad | TLS |

Ojo: Gmail completa solo el servidor con los datos de Cloudflare, que **no envían**. Hay que corregirlo a mano.

Tercer pecado, y este es serio: saqué una captura de pantalla con la contraseña de aplicación a la vista. Esa contraseña da acceso total a tu cuenta de Google. La borré, generé otra y esta vez la pegué sin mostrársela a nadie. **No hagas capturas de contraseñas.**

3. **Para no caer en spam:** en el DNS de Cloudflare hay un registro TXT que empieza con `v=spf1`. Se edita, no se duplica, y queda así:

```
v=spf1 include:_spf.mx.cloudflare.net include:_spf.google.com ~all
```

## Paso 5: el laboratorio

Tenía Windows 11 en una notebook por laburo, y la idea original era hacer dual boot. Al final mandé Windows a una Surface y dejé una **ThinkPad X1 Carbon de 2017 entera para Linux**. Menos riesgo y menos dolor de cabeza.

Elegí **Debian 13 "trixie" con KDE Plasma**. La última Debian que había probado era la 11, y me había quedado la idea de un sistema rápido pero pelado, con el video horrible. Debian 13 es otra cosa: trae el firmware no libre incluido en el instalador, y anda demasiado bien.

La imagen se baja de [debian.org/CD/live](https://www.debian.org/CD/live/): el archivo `debian-live-13.x.x-amd64-kde.iso`. Bajá también `SHA256SUMS` y verificá que la ISO llegó sana:

```
sha256sum -c SHA256SUMS --ignore-missing
```

Tiene que decir **OK**. Después la grabás en un pendrive, arrancás con F12, probás en modo live que anden la imagen, el wifi y el audio, y recién ahí instalás.

## Tropiezo 1: el reloj que rompió todo

Primer `sudo apt update` y todo en rojo:

```
OpenPGP signature verification failed: ... InRelease:
Verifying signature: Not live until 2026-12-10T19:49:07Z
```

"Not live until" quiere decir "esta firma todavía no es válida". O sea: **el reloj estaba atrasado**. Tres horas atrás, para ser exacto, y sin ningún servicio que sincronizara la hora. Para el sistema, las firmas de Debian venían del futuro.

Así se diagnostica:

```
timedatectl
```

Si dice `System clock synchronized: no` y `NTP service: n/a`, es esto. La solución:

```
sudo timedatectl set-timezone America/Asuncion
sudo timedatectl set-local-rtc 0
sudo timedatectl set-time "AAAA-MM-DD HH:MM:SS"
sudo apt update
sudo apt install systemd-timesyncd
sudo timedatectl set-ntp true
```

Cambiá la zona horaria por la tuya, y la hora por la hora real del momento.

**Nunca, pero nunca**, le hagas caso a quien te diga que saltees la verificación de firmas con `--allow-insecure` o `trusted=yes`. La firma es lo que garantiza que lo que instalás viene de Debian. Acá el problema era el reloj, no las firmas.

## Tropiezo 2: la notebook que no despertaba

Cerraba la sesión, suspendía, apretaba una tecla… y nada. Para alguien que viene de Windows o de Mac, una máquina que no despierta con una tecla está rota.

El diagnóstico:

```
cat /sys/power/mem_sleep
cat /sys/devices/platform/i8042/serio0/power/wakeup
```

A mí me dio `s2idle [deep]` y `disabled`. Traducido: la máquina usaba la suspensión clásica (`deep`), que apaga hasta el teclado, y encima el teclado no tenía permiso para despertarla.

La prueba, que se borra sola al reiniciar:

```
echo s2idle | sudo tee /sys/power/mem_sleep
echo enabled | sudo tee /sys/devices/platform/i8042/serio0/power/wakeup
systemctl suspend
```

Despertó con la primera tecla. Pero hay letra chica: en equipos de esa época, el modo `s2idle` puede gastar bastante más batería mientras duerme. Antes de dejarlo fijo, lo estoy midiendo una noche entera. El resultado va en la próxima entrada.

## Lo que aprendí, y cómo lo va a traer Plaza

- **Sin commit no pasó nada.** Git es una máquina de fotos, no un FTP.
- **Las firmas dependen del reloj.** Plaza va a traer la hora sincronizada desde el primer arranque.
- **La suspensión no es un detalle.** Plaza va a elegir el modo según lo que mida en cada equipo, no según una opinión.
- **Nada de capturas con contraseñas.** Esta no la trae Plaza: la traés vos.

Cada tropiezo de esta bitácora es algo que la persona que use Plaza no va a tener que vivir. Para eso existe.

Nos vemos el miércoles que viene.

— Pablo
