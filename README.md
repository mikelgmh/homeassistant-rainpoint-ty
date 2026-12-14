# RainPoint-TY para Home Assistant (TTP106W y serie T)

Integración en desarrollo para la familia **Tuya / serie T** de RainPoint: `TTP*`, `TTV*`, `TWG*`, `TCS*`.
Empieza con el caso concreto **TTP106W (bomba de riego WiFi)**.

> Estado: **v0.1.0 scaffold instalable**. Aún no controla la bomba directamente.
> El objetivo de esta versión es dejar el repo listo en HACS/Marketplace y guiarte por la validación sin código que nos dará los datapoints reales para la v0.2.

## Por qué existe este repo (resumen de la investigación)

Leída la doc oficial del addon HomGar:

- https://github.com/brettmeyerowitz/homeassistant-homgar/wiki/RainPoint-App-and-Device-Compatibility

Tu TTP106W **no es un modelo H que falte añadir**. Pertenece a otro ecosistema:

| | Ecosistema H (soportado por HomGar) | Tu ecosistema T |
|---|---|---|
| Modelos | HCS, HTV, HWG... | TTV, TTP, TWG, TCS... |
| App | HomGar / RainPoint Smart+ / Home | RainPoint-TY |
| Nube | HomGar cloud | Tuya |
| Integración HomGar | ✅ | ❌ explícitamente fuera de alcance |

Añadirlo a HomGar no sería "añadir un ID": haría falta otra auth, discovery y comandos Tuya. Por eso este repo es una integración **nueva e independiente**, que reutiliza patrones de arquitectura HACS pero con comunicación Tuya.

## Plan del proyecto

- **Fase 0 (esta semana, sin programar, 15-30 min):** probar si el TTP106W funciona con la app **Smart Life** + integración oficial **Tuya** de HA. La comunidad ya validó este camino para TTV203/TTV103 con escenas `tap-to-run`. Ver `docs/FASE0-smartlife-tuya.md`.
- **Fase 1 (cuando Fase 0 funcione):** extraer **datapoints (DPs)** reales del TTP106W desde Tuya IoT Platform → Device debugging + `tools/dump_tuya.py`. Ver `docs/FASE1-descubrir-dps.md`.
- **Fase 2 (v0.2):** `switch` + `sensor` mínimos (on/off, batería, falta de agua) con **apagado seguro**.
- **Fase 3 (v0.3+):** duración, planes de riego, notificaciones, modo local (LocalTuya/tuya-local) si el dispositivo lo permite.

Regla de seguridad: nunca dejar el riego sin límite de duración ni sin failsafe. Incluido blueprint `blueprints/automation/rainpoint_ty/safe_watering.yaml`.

## Instalación (HACS / Marketplace en HA 2026.11+)

### Opción A: repositorio personalizado (disponible ya mismo tras el primer push)

1. HA → **Ajustes → Marketplace → ⋯ → Repositorios personalizados**
2. Añade `https://github.com/mikelgmh/homeassistant-rainpoint-ty` como **Integración**, Instalar, Reiniciar.
3. **Ajustes → Dispositivos y servicios → Añadir integración → RainPoint-TY**.

También vale instalación manual copiando `custom_components/rainpoint_ty` a `config/custom_components/`.

### Lo que verás en v0.1.0

La entrada de configuración se crea correctamente pero **no crea entidades todavía**. Es normal: sirve para validar instalación y preparar la v0.2 con tus DPs.

## Qué necesito de ti ahora

1. Haz la **Fase 0** y dime:
   - ¿El TTP106W se deja vincular en Smart Life / Tuya Smart? (sí/no + captura)
   - ¿Aparece en la integración oficial Tuya de HA? ¿Como qué entidades?
   - Descarga **Diagnóstico** del dispositivo (⋯ → Descargar diagnóstico) y pégalo en un issue (quita tokens).
2. Si Fase 0 falla, probamos `tuya-local` / `LocalTuya` mapeando DPs a mano.

## Estructura

```
custom_components/rainpoint_ty/  integración (scaffold)
blueprints/automation/rainpoint_ty/safe_watering.yaml  apagado seguro
tools/dump_tuya.py  escaneo tinytuya + guía cloud
docs/FASE0-smartlife-tuya.md  prueba sin código
docs/FASE1-descubrir-dps.md  cómo obtener DPs
```

## Compatibilidad

- No modifica `homeassistant-homgar`. Lo usa solo como referencia de UX HACS.
- Modelos objetivo: serie T Tuya. Confirmado: TTP106W. Probables: TTV, TWG, TCS (a validar con DPs).

## Licencia

MIT. No afiliado a RainPoint, Tuya ni Home Assistant.
