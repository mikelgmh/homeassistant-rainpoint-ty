# Fase 0 — Validar TTP106W con Smart Life + integración oficial Tuya (sin programar)

Tiempo: 15-30 min. No tocas código. Si esto funciona, nos ahorra el 70% del desarrollo.

## 0. Contexto

Tu bomba hoy está en la app **RainPoint-TY**. Esa app es un "vestido" sobre **Tuya**.
La comunidad ya consiguió integrar TTV203/TTV103 (misma familia T) así:

1. Desvincular de RainPoint-TY
2. Vincular en **Smart Life** (o Tuya Smart)
3. Crear escenas `tap-to-run` ON/OFF
4. Esas escenas aparecen como entidades en HA vía integración **Tuya** (oficial o HACS)

Referencia: https://community.rainpoint.com/t/rainpoint-homgar-integration-for-home-assistant-smart-home-ecosystem/232

## 1. Re-vincular a Smart Life

1. En RainPoint-TY: elimina el TTP106W (solo desvincula, no resetees la bomba aún si te da miedo perder planes).
2. Pon la bomba en pairing: USB conectado (¡obligatorio para WiFi!), mantén botón WiFi 5s hasta parpadeo rápido.
3. En **Smart Life** → + → Añadir dispositivo. Si no aparece como RainPoint, prueba "Bomba", "Riego", o modo EZ/AP.
4. Usa WiFi **2.4 GHz** (separa SSIDs si tu router es dual).
5. Si Smart Life no lo encuentra tras 2 intentos, prueba con **Tuya Smart** (misma nube, distinto cliente). Anota el resultado: esto ya es un dato valioso.

> ¿Dudabas si funcionaría con Smart Life? Es la prueba clave: ambos usan la misma nube Tuya, pero el firmware a veces está "bloqueado" al vendor (RainPoint-TY). Solo se sabe probando. No rompes nada: siempre puedes re-vincular a RainPoint-TY.

## 2. Integración oficial Tuya en HA

Ya usas el plugin oficial, perfecto:

1. Tuya IoT Platform → vincula tu cuenta Smart Life escaneando el QR (si aún no lo hiciste con esa cuenta).
2. HA → Ajustes → Dispositivos y servicios → Tuya → recarga.
3. Busca el TTP106W. Anota:
   - ¿Aparece como dispositivo? ¿ID?
   - ¿Qué entidades crea? (aunque sea solo un switch genérico)
   - Descarga **Diagnóstico** y guárdalo.

## 3. Escenas tap-to-run (truco comunitario)

Si el dispositivo aparece pero sin controles útiles:

1. En Smart Life crea 2 escenas: `Riego ON` (encender bomba X min) y `Riego OFF`.
2. En HA recarga Tuya: las escenas llegan como `scene.*` / botones.
3. Actívalas desde HA y comprueba que riegan de verdad.
4. Si funcionan, ya tienes **v0 funcional sin programar**: automatiza con esas escenas + el blueprint de apagado seguro de este repo.

## 4. Qué reportar

Abre un issue en este repo con:

- [ ] ¿Vinculado en Smart Life? (sí/no, qué app y versión)
- [ ] ¿Visible en Tuya HA? (captura + lista entidades)
- [ ] Diagnóstico JSON (limpia `access_token`, `local_key` antes de subirlo; mejor por privado si lleva claves)
- [ ] ¿Escenas tap-to-run funcionan desde HA?

Con eso pasamos a Fase 1.
