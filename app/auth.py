usuarios = {
    "ricardo@gmail.com": "1234",
    "diana@gmail.com": "abcd",
    "prueba@sena.edu.co": "sena2025"
}

def iniciar_sesion(correo: str, contraseña: str) -> bool:
    if not correo or not contraseña:
        return False
    stored = usuarios.get(correo)
    return stored is not None and stored == contraseña
