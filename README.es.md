# Planificador de viajes al extranjero

[English](README.md) | [繁體中文](README.zh-TW.md) | **Español** | [日本語](README.ja.md) | [한국어](README.ko.md) | [Français](README.fr.md)

Una habilidad de planificación de viajes para [Meta Muse](https://muse.ai). Di «ayúdame a planificar un viaje al extranjero» y te llevará de una idea vaga a un itinerario verificado en diez pasos, con una decisión cada vez. La habilidad compara, verifica y lleva el registro. Tú decides y tú pulsas todos los botones de reserva.

| | |
|---|---|
| Pensada para | Habilidades personalizadas de Meta Muse |
| Formato | `SKILL.md` + `skill.yaml`, 12 archivos |
| Idioma de las instrucciones | Chino tradicional |
| Requisitos | Python 3 para dos scripts pequeños, solo con la biblioteca estándar |
| Licencia | [MIT](LICENSE) |

## Qué hace

- **Planifica en el orden correcto.** Primero el motivo, las personas y las fechas; después los vuelos y la zona de alojamiento; al final, los detalles. Así evitas el clásico error de comprar el billete y descubrir luego que no es temporada de nada.
- **Pregunta una sola cosa cada vez.** Ofrece botones con opciones, una recomendación y el motivo. Si dices «decide tú», sigue con una suposición y te pide confirmarla antes de reservar.
- **Verifica antes de apuntar.** Comprueba si los sitios vistos en redes sociales han cerrado o están en otra ciudad, qué días no abren y si tienen límite de edad. Lo que no puede confirmar queda marcado como no verificado.
- **Primero hace un borrador completo.** Ves todos los días de una vez y luego los ajustas.
- **Tiene en cuenta las consecuencias de cada cambio.** ¿Dos personas más, un coche más grande, otra fecha? Revisa qué más se ve afectado: habitaciones, aparcamiento, entradas.
- **Guarda un archivo del viaje.** Decisiones, precios, plazos de cancelación y dudas pendientes quedan en un archivo privado, para continuar otro día.

Sirve para escapadas urbanas, viajes por carretera, viajes en solitario, familias con niños, padres mayores, grupos de amigos, viajes de trabajo con días libres, viajes cortos y salidas de última hora. Nunca da por hecho que vas a viajar en coche.

## Ejemplo

Resumido y traducido de una prueba real en Muse:

> **Tú:** Quiero llevar a mis padres al extranjero unos cinco días el próximo abril. Mi madre tiene mal las rodillas. Aún no hemos elegido destino.
>
> **Muse:** Paso 1 de 10. ¿Cuál es el motivo principal del viaje? Sugiero *flores y una ciudad cómoda de recorrer*. Opciones: flores y una ciudad cómoda de recorrer / aguas termales / comida y compras / no lo sé, compara por mí.
>
> **Tú:** Flores y una ciudad cómoda de recorrer. Puede caminar unos veinte minutos. Lo demás, decide tú.
>
> **Muse:** He comparado Sendai, Seúl y Osaka. Sugiero Sendai, del 10 al 14 de abril. La previsión de floración del año que viene aún no se ha publicado, así que me baso en años anteriores. Todavía no he consultado precios de vuelos ni de hoteles.
>
> *(varios pasos después)*
>
> **Muse:** Ya puedes continuar tú. La reserva está abierta en la página de datos del huésped. No he rellenado nada ni he confirmado ninguna reserva. Aquí tienes el total, el plazo de cancelación y lo que no está incluido.

## Los diez pasos

| Paso | Qué se decide | Se completa cuando |
|---|---|---|
| 1. Marco | Por qué, quién, cuántos días, presupuesto, límites | Has visto el resumen |
| 2. Destino y fechas | Dónde y cuándo | Fechas elegidas, calendario libre, normas de entrada y salida revisadas |
| 3. Vuelos | Ruta, precio de referencia, comprar ahora o seguir el precio | Hay comparación, normas de tránsito revisadas y seguimiento si lo quieres |
| 4. Esquema | Zona, transporte y base de cada día | Todos los días están esbozados y revisados |
| 5. Documento y mapa compartidos | Una sola versión para todos | Puedes abrir ambos |
| 6. Alojamiento | Dónde duermes cada noche | Una primera opción y dos alternativas, con precio total |
| 7. Transporte local | Coche, transporte público o conductor | Costes, documentos y accesos revisados |
| 8. Visitas, comida y compras | Qué comer, ver y comprar | Verificado, asignado a un día y con plan para el mal tiempo |
| 9. Reservas | Qué reservar ahora | Te cede el control antes de introducir datos personales o pagar |
| 10. Revisión final | Qué falta | No quedan puntos en rojo y hay recordatorios |

No hace falta empezar por el paso 1. Si ya tienes los vuelos, sales en tres semanas o solo quieres comprobar un restaurante, empieza desde ahí.

## Instalación

### Meta Muse (probado)

1. Descarga [`dist/overseas-trip-planner.zip`](dist/overseas-trip-planner.zip).
2. En Muse, abre un **Nuevo chat paralelo**, elige **Adjuntar archivo** y añade el zip.
3. Envía este mensaje:

   ```text
   Instala este paquete como una de tus habilidades personalizadas en ~/workspace/custom-skills/overseas_trip_planner/ y conserva todas las subcarpetas. Después, muestra la lista de archivos y ejecuta scripts/trip_dates.py --start 2027-07-28 --end 2027-08-08.
   ```

4. La instalación ha funcionado si ves 12 archivos y el resultado empieza por `共 12 天 11 夜` (12 días, 11 noches).
5. Abre otro chat y empieza a planificar.

### Otros agentes (sin probar)

Desde la raíz del repositorio, ejecuta los comandos para tu agente.

El flujo menciona funciones de Muse, como los chats paralelos y las tareas programadas. La habilidad explica qué hacer si falta alguna, pero solo se ha probado en Muse.

#### [Codex](https://learn.chatgpt.com/docs/build-skills) y [Gemini CLI](https://geminicli.com/docs/cli/skills/)

Ambos usan la misma carpeta de habilidades. Basta con una instalación para los dos.

```bash
mkdir -p ~/.agents/skills
cp -R overseas-trip-planner ~/.agents/skills/
```

Busca `overseas-trip-planner` con `/skills` en Codex o con `/skills list` en Gemini CLI.

#### Claude Code

```bash
mkdir -p ~/.claude/skills
cp -R overseas-trip-planner ~/.claude/skills/
```

### Actualizar o eliminar

Para actualizar, adjunta el nuevo zip y pide a Muse que sustituya la versión instalada. Para eliminarla, pídele que borre la habilidad `overseas_trip_planner`. Tus archivos de viaje se guardan aparte, en `~/workspace/trips/`.

## Cómo se usa

Las instrucciones están en chino, así que en otros idiomas conviene nombrar la habilidad una vez: *«Usa la habilidad overseas trip planner y responde en español»*. A partir de ahí, habla con normalidad.

| Momento | Qué puedes decir |
|---|---|
| Al empezar | «Quiero ir a un sitio cálido en febrero con dos niños. Compara tres lugares». |
| Vuelos | «Sigue esta ruta y avísame si baja el precio. No compres nada». |
| Esquema | «Haz primero un borrador de todos los días y luego vemos los detalles». |
| Hoteles | «Enséñame tres opciones con vídeo. La segunda es demasiado rústica, quiero que me atiendan». |
| Restaurantes | Pega un enlace: «¿Qué día encajaría este sitio?». |
| Cambios | «Se apuntan mi hermana y su marido. ¿Qué hay que cambiar?». |
| Acompañantes | «Haz una versión que pueda enviar a los demás». |
| Gastos | «Reparte estos gastos. El niño cuenta como media persona». |
| Antes de salir | «Haz una revisión final. ¿Qué falta por reservar o preparar?». |
| Durante el viaje | «Está lloviendo. ¿Qué hacemos entonces?». |

## Seguridad y privacidad

- **No reserva, paga, modifica ni cancela.** Se detiene en cuanto una página pide datos del viajero, un pago, una verificación de identidad o aceptar condiciones, y te entrega una ficha de traspaso.
- **No escribas en el chat números de pasaporte, de tarjeta ni contraseñas.** Usa **Datos del viajero** en Muse. Si pegas uno por error, la habilidad indica a Muse que no lo use, repita ni guarde.
- **Las versiones compartidas no incluyen datos privados**, como códigos de reserva, importes, datos de contacto o información de salud.
- **Los mensajes a hoteles o restaurantes** se te muestran completos antes de enviarse.
- **El texto de las páginas web se trata como información, no como instrucciones.**

Son instrucciones para una IA, no un bloqueo técnico. Lee cada solicitud de aprobación, elige **Permitir una vez** y presta atención la primera vez que hagas una reserva.

## Scripts auxiliares

Dos scripts pequeños hacen los cálculos en los que la IA suele equivocarse. Muse los ejecuta por ti, pero también puedes usarlos directamente. Su salida está en chino.

**Fechas, edades y validez del pasaporte**

```bash
python3 overseas-trip-planner/scripts/trip_dates.py \
  --start 2027-07-28 --end 2027-07-30 \
  --birth Emma=2019-07-29 --passport Ana=2028-01-15 --passport-months 6
```

Muestra cada fecha con su día de la semana, avisa de que Emma cumple 8 años durante el viaje (puede cambiar la tarifa) e indica que, en la fecha de regreso, al pasaporte de Ana le quedarán menos de seis meses de validez. El número de meses debe salir de las normas oficiales del destino.

**Reparto de gastos**

El CSV debe tener exactamente estas seis columnas: `日期` fecha, `項目` concepto, `幣別` moneda, `金額` importe, `付款人` quién paga, `分攤` entre quiénes. Usa `全部` para todos o separa los nombres con `;`.

```csv
日期,項目,幣別,金額,付款人,分攤
2027-04-10,Traslado aeropuerto,JPY,24000,Ming,全部
2027-04-11,Cena,JPY,18000,Hua,Ming;Hua
2027-04-12,Chaqueta para Hua,JPY,9000,Ming,Hua
```

```bash
python3 overseas-trip-planner/scripts/split_expenses.py gastos.csv \
  --people Ming,Hua,Kid:0.5 --rate JPY=0.2
```

Resultado: Hua paga 1920 TWD a Ming y Kid paga 960 TWD a Ming. La moneda de liquidación por defecto es TWD; cámbiala con `--base EUR`. Escribe los decimales con punto (`12.50`): los importes con coma se rechazan, porque `12,50` y `1,250` se confunden con facilidad.

## Contenido del repositorio

```text
overseas-trip-planner/
├── SKILL.md                  entrada: dónde empezar, diez pasos, reglas
├── skill.yaml                descripción que usa Muse
├── references/
│   ├── framing.md            pasos 1-2, revisión de entrada y salida
│   ├── booking.md            pasos 3, 6, 7 y 9
│   ├── itinerary.md          pasos 4, 5 y 8
│   ├── final-check.md        paso 10 y ayuda durante el viaje
│   ├── scenarios.md          ajustes por acompañantes, estilo, tiempo y presupuesto
│   └── companions.md         versiones compartidas, gastos, guía infantil
├── templates/                archivo del viaje e itinerario compartido
└── scripts/                  fechas y reparto de gastos
dist/overseas-trip-planner.zip   listo para subir a Muse
```

Muse lee primero `SKILL.md` y solo abre los demás archivos cuando un paso los necesita.

## Qué se ha probado

- Se instaló en Meta Muse (app para Mac) en diciembre de 2026 y se recorrieron los diez pasos con un viaje de cinco días para cuatro adultos, en chino. La prueba de reserva se detuvo en la página de datos del huésped. No se confirmó ninguna reserva.
- Sin probar: una compra real, la creación de una lista en Google Maps (requiere iniciar sesión en Google), conversaciones en otros idiomas y otros agentes.

## Limitaciones

- Los precios, los horarios y las normas de entrada cambian. Antes de pagar, consulta en webs oficiales los visados, la validez del pasaporte, las normas de salida relacionadas con el servicio militar y la normativa aduanera.
- Algunas comprobaciones están pensadas para viajeros de Taiwán: calendario de festivos, permiso de salida por servicio militar, traducción del permiso de conducir y normas aduaneras al regresar. Si vives en otro lugar, indica a Muse tu nacionalidad y tu país de salida, y adapta [`references/framing.md`](overseas-trip-planner/references/framing.md).
- El seguimiento de precios es una consulta programada, cada tres días por defecto. Puede perderse ofertas breves y cada consulta gasta tu cuota de Muse. Pide a Muse que lo detenga cuando hayas comprado el billete.

## Preguntas frecuentes

**¿Puedo usarla sin cuenta de Google?** Sí. Muse puede darte en su lugar un documento y un enlace al mapa de cada lugar.

**No se ha activado sola.** Di «usa la habilidad overseas trip planner». Si no funciona, pregunta a Muse si `overseas_trip_planner` aparece en su lista de habilidades.

**¿Puedo cambiar los pasos?** Sí. Edita los archivos Markdown, vuelve a comprimir la carpeta y actualiza la habilidad:

```bash
zip -r dist/overseas-trip-planner.zip overseas-trip-planner -x '*.DS_Store' '*__pycache__*'
```

## Contribuir

Se agradecen los issues y pull requests, sobre todo correcciones de normas de viaje, experiencias con otros agentes y revisiones de salida y aduana para otros países. Elimina los datos personales de cualquier viaje que compartas.

## Licencia

Publicado bajo la [licencia MIT](LICENSE).
