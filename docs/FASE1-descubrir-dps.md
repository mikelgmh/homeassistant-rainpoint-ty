# Fase 1 — Descubrir datapoints (DPs) reales del TTP106W

Sin DPs reales no se puede programar la integración. Los ejemplos "DP1=on/off" que circulan por IAs son inventados.

## Opción A (recomendada): Tuya IoT Platform → Device debugging

1. https://iot.tuya.com → Cloud → tu proyecto → Devices → tu TTP106W → **Debug Device**.
2. Pestaña **Device Logs** + pestaña de DPs.
3. Enciende/apaga desde Smart Life y anota qué DP cambia.
4. Busca códigos típicos de riego/bomba: `switch`, `switch_1`, `time_total`, `countdown`, `battery`, `fault`, `lack_water`, `work_state`.
5. Exporta la lista: `code`, tipo (bool/int/enum), rango, descripción.

Pega esa tabla en un issue. Ejemplo de formato que nos sirve:

```
DP code | ID | tipo | valores | observado
switch_1 | 1 | bool | true/false | enciende bomba
countdown | 9 | int | 20-1800s | duración riego
battery_percentage | 14 | int | 0-100 | nivel batería
fault | 11 | enum | lack_water/... | aviso falta agua
```

## Opción B: escaneo local con tinytuya

Requiere `Device ID`, `IP local` (IP fija en router) y `Local Key` (sale en IoT Platform).

```bash
pip install -r tools/requirements-tools.txt
python tools/dump_tuya.py --scan
python tools/dump_tuya.py --device <DEVICE_ID> --ip <IP> --key <LOCAL_KEY> --version 3.3
```

El script **no guarda claves**, solo vuelca estado por consola para que copies los DPs.

Cierra la app Smart Life en el móvil antes de escanear (Tuya solo permite 1 conexión TCP local).

Prueba versiones de protocolo 3.2 / 3.3 / 3.4 si no devuelve datapoints.

## Opción C: LocalTuya / tuya-local como sonda

1. Instala `LocalTuya` (fork compatible HA 2026) o `tuya-local` desde Marketplace.
2. Añade el TTP106W con IP + Local Key.
3. El asistente muestra los DPs vivos durante el setup: haz captura.
4. No elijas una plantilla al azar si tu modelo no está: configura manual 1 switch con DP1 y mira qué pasa.

## Seguridad

- Nunca subas al repo `local_key`, `access_token` ni `device_id` completos.
- Comparte por issue solo `code`/tipos/rangos, o el diagnóstico con secretos tachados.
