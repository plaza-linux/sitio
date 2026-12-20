Title: Plaza Linux: la idea
Date: 2026-12-20 09:00
Slug: la-idea
Category: Bitácora
Status: published
Summary: Qué es Plaza, para quién es y cómo se construye: un Linux clásico, upstream y con un copiloto que trabaja en tu computadora.

Linux ya está listo para la gente. Hace años que lo está. Arranca rápido, es seguro, no te llena de publicidad y no te obliga a cambiar de computadora cada tres años. Y sin embargo, la mayoría de quienes lo prueban vuelven a Windows.

No vuelven porque Linux sea malo. Vuelven por el último tramo: el video que no se reproduce, la impresora que no aparece, el juego que no arranca, la notebook que no despierta de la suspensión, el mensaje de error que nadie explica. Casi todo anda. Y ese "casi" es lo que expulsa.

Plaza existe para cerrar ese último tramo.

## Qué es Plaza

Plaza es una distribución de Linux clásica: barra abajo, menú de inicio, ventanas con bordes. Quien viene de Windows encuentra cada cosa donde la busca, sin que el sistema intente parecerse a nada.

Por dentro, no inventa nada:

- **Debian estable** como base, por su solidez y sus años de soporte.
- **KDE Plasma** como escritorio, completo y flexible.
- **Calamares** como instalador, claro y probado.

Lo que Plaza agrega es el trabajo que nadie quiere hacer: que todo ande desde el primer arranque. Codecs, drivers, juegos, impresoras, la hora del sistema, la suspensión, las apps que la gente usa todos los días.

## Los principios

1. **Upstream o nada.** Plaza solo junta y configura piezas que ya existen. Si Plaza desaparece, todo lo que hay debajo sigue vivo, y tu computadora también.
2. **A la carte.** Pocas opciones, bien elegidas. Una aplicación por función, salvo para la compatibilidad con Windows, donde se ofrece todo lo que haga falta.
3. **La base no se negocia.** Arrancar, conectarse, sonar, imprimir, suspender y despertar, reproducir video. Antes que cualquier función nueva, esto tiene que funcionar.
4. **Honestidad sobre las licencias.** La base es software libre. Lo que no lo es (drivers de NVIDIA, navegadores privativos, fuentes de Microsoft) se declara, se explica y se puede quitar.
5. **Sin espiar.** Nada sale de tu computadora si vos no lo elegís.

## El mozo

Plaza trae un copiloto que corre en tu propia computadora. Le preguntás "¿dónde está mi Word?", "¿cómo imprimo?" o "¿por qué no se actualiza el sistema?", y te responde con un manual escrito a partir de problemas reales.

El mozo puede proponer cambios, pero nunca toca el sistema sin tu permiso. Antes de cada cambio guarda una instantánea, para que siempre puedas volver atrás.

Es la diferencia entre un asistente que te observa y uno que te sirve.

## Para quién es

- Para quien deja Windows y quiere que las cosas simplemente anden.
- Para el curioso con una computadora modesta, que necesita una base que funcione para poder ir más lejos.
- Para centros de estudio y laboratorios, que necesitan equipos estables por años.

Y para quien quiera ir más allá: Plaza incluye herramientas para correr otras distros en contenedores, laboratorios de seguridad y la posibilidad de remasterizar el sistema a tu medida.

## Lo que Plaza no es

Plaza no es un fork, no es una tecnología nueva y no promete magia. No compite con las grandes distros: toma su mejor trabajo y lo termina de pulir para un público concreto.

Tampoco es una empresa. Es un proyecto personal, hecho a la luz del día.

## Cómo se construye

La receta completa de Plaza es pública: cualquiera puede leerla, copiarla y armar su propia imagen.

El mantenimiento sigue un modelo simple. Una inteligencia artificial hace el trabajo de rutina: sigue las novedades de Debian, arma la imagen, la prueba en una máquina virtual y deja un informe. Una persona revisa, aprueba o rechaza, y toma las decisiones. Nada entra sin esa firma.

Así, una distribución puede mantenerse con una sesión por semana, sin depender del entusiasmo de un momento.

## Qué viene

El camino está dividido en etapas, y cada una termina con una prueba concreta:

1. **Laboratorio:** la primera imagen, armada y probada en equipos reales.
2. **Campo:** instalaciones en computadoras de usuarios que vienen de Windows, registrando cada pregunta.
3. **El mozo:** la primera versión del copiloto, entrenada con esas preguntas.
4. **Comunidad:** la imagen pública, la documentación y las guías.

Esta bitácora se publica los miércoles. Cada entrada cuenta qué se hizo, qué se decidió y qué falta, con los pasos para que puedas repetirlo en tu propia computadora.

Plaza recién empieza. Si querés seguirlo, este es el lugar.
