"""
Generador y evaluador de contraseñas seguras
============================================
Usa el módulo `secrets` (pensado para seguridad), no `random`.

Uso:
    python src/contrasenas.py --largo 16 --cantidad 3
    python src/contrasenas.py --evaluar "MiClave123"
"""
import argparse
import secrets
import string

SIMBOLOS = "!@#$%&*?-_+="


def generar(largo: int = 16, simbolos: bool = True) -> str:
    """Genera una contraseña que siempre incluye minúscula, mayúscula, número (y símbolo)."""
    if largo < 8:
        raise ValueError("Una contraseña segura tiene al menos 8 caracteres")

    grupos = [string.ascii_lowercase, string.ascii_uppercase, string.digits]
    if simbolos:
        grupos.append(SIMBOLOS)

    # Un carácter garantizado de cada grupo...
    caracteres = [secrets.choice(grupo) for grupo in grupos]
    # ...y el resto al azar entre todos
    todos = "".join(grupos)
    caracteres += [secrets.choice(todos) for _ in range(largo - len(caracteres))]
    # Mezclamos para que los obligatorios no queden siempre al principio
    secrets.SystemRandom().shuffle(caracteres)
    return "".join(caracteres)


def evaluar(clave: str) -> tuple[int, str]:
    """Devuelve (puntaje de 0 a 5, descripción)."""
    puntos = 0
    puntos += len(clave) >= 12
    puntos += any(c.islower() for c in clave)
    puntos += any(c.isupper() for c in clave)
    puntos += any(c.isdigit() for c in clave)
    puntos += any(not c.isalnum() for c in clave)
    niveles = ["Muy débil", "Muy débil", "Débil", "Aceptable", "Fuerte", "Muy fuerte"]
    return puntos, niveles[puntos]


def main():
    parser = argparse.ArgumentParser(description="Genera o evalúa contraseñas.")
    parser.add_argument("--largo", type=int, default=16)
    parser.add_argument("--cantidad", type=int, default=1)
    parser.add_argument("--sin-simbolos", action="store_true")
    parser.add_argument("--evaluar", metavar="CLAVE")
    args = parser.parse_args()

    if args.evaluar:
        puntos, texto = evaluar(args.evaluar)
        print(f"Seguridad: {texto} ({puntos}/5)")
        return
    for _ in range(args.cantidad):
        print(generar(args.largo, not args.sin_simbolos))


if __name__ == "__main__":
    main()
