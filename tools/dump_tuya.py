"""Vuelca estado Tuya para descubrir DPs del TTP106W.

Uso:
  pip install -r tools/requirements-tools.txt
  python tools/dump_tuya.py --scan
  python tools/dump_tuya.py --device DEVICE_ID --ip 192.168.1.X --key LOCAL_KEY --version 3.3

No envía nada a ningún servidor. Solo imprime por consola.
No pegues LOCAL_KEY / DEVICE_ID en issues públicos.
"""
from __future__ import annotations

import argparse
import json


def cmd_scan(_args):
    try:
        import tinytuya
    except ImportError:
        print("Falta tinytuya. Instala con: pip install -r tools/requirements-tools.txt")
        raise SystemExit(1)
    print("Escaneando red local (cierra Smart Life en el móvil)...")
    devices = tinytuya.deviceScan(False, 10)
    print(json.dumps(devices, indent=2, default=str))
    print("\nFíjate en 'gwId' (= Device ID) y 'ip' de tu TTP106W.")


def cmd_device(args):
    try:
        import tinytuya
    except ImportError:
        print("Falta tinytuya. Instala con: pip install -r tools/requirements-tools.txt")
        raise SystemExit(1)
    d = tinytuya.Device(args.device, args.ip, args.key, version=float(args.version))
    print(f"Estado {args.device} @ {args.ip} v{args.version}:")
    try:
        data = d.status()
    except Exception as exc:  # noqa: BLE001
        print(f"Error leyendo estado: {exc}")
        print("Prueba otra versión (--version 3.2 / 3.3 / 3.4) y cierra la app del móvil.")
        raise SystemExit(2)
    print(json.dumps(data, indent=2, default=str))
    print("\nCopia la sección 'dps' (ej. {'1': True, '9': 300}) para el issue, sin la key.")


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("scan", help="escanear red local")
    s.set_defaults(func=cmd_scan)
    g = sub.add_parser("device", help="leer estado de un dispositivo")
    g.add_argument("--device", required=True)
    g.add_argument("--ip", required=True)
    g.add_argument("--key", required=True)
    g.add_argument("--version", default="3.3")
    g.set_defaults(func=cmd_device)
    args = p.parse_args()
    # compat: permitir --scan como flag antiguo
    if args.cmd in ("scan", "device"):
        if args.cmd == "scan":
            return cmd_scan(args)
        return cmd_device(args)


if __name__ == "__main__":
    main()
