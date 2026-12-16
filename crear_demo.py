"""Crea (o recrea) la base de datos de demostración con 5 pacientes FICTICIOS.

Uso:  python crear_demo.py            -> crea la demo si la base está vacía
      python crear_demo.py --reiniciar -> borra la base de trabajo y la recrea (pide confirmación)
"""
import sys
from core.db import get_context
from core.models import Patient
from core.seed import seed_demo


def main() -> None:
    reset = "--reiniciar" in sys.argv
    if reset:
        resp = input("Esto BORRA la base de trabajo actual y crea la demo ficticia. Escriba SI para continuar: ")
        if resp.strip().upper() != "SI":
            print("Cancelado.")
            return
    ctx = get_context()
    if reset:
        import shutil
        db = ctx.paths.db
        ctx.dispose()
        for f in (db, db.with_name(db.name + "-wal"), db.with_name(db.name + "-shm")):
            if f.exists():
                f.unlink()
        shutil.rmtree(ctx.paths.files, ignore_errors=True)
        ctx = get_context(reset=True)
    with ctx.session() as s:
        hay = s.query(Patient).count()
    if hay and not reset:
        print(f"La base ya tiene {hay} paciente(s). No se modificó. Use --reiniciar para recrear la demo.")
        return
    aliases = seed_demo(ctx)
    print("Demo creada con pacientes ficticios:", ", ".join(aliases))
    print("Carpeta de datos (fuera del código):", ctx.paths.root)


if __name__ == "__main__":
    main()
