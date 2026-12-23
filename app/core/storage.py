import uuid
from pathlib import Path

from app.core.config import settings

MAX_PREUVE_OCTETS = 5 * 1024 * 1024  # 5 Mo


def detecter_extension(contenu: bytes) -> str | None:
    """Reconnaît le vrai format par les premiers octets, pas par le nom du fichier."""
    if contenu.startswith(b"\xff\xd8\xff"):
        return ".jpg"
    if contenu.startswith(b"\x89PNG\r\n\x1a\n"):
        return ".png"
    if contenu.startswith(b"%PDF-"):
        return ".pdf"
    return None


def enregistrer_fichier(colis_id: int, extension: str, contenu: bytes) -> str:
    dossier = Path(settings.upload_dir)
    dossier.mkdir(parents=True, exist_ok=True)
    # on n'utilise jamais le nom envoyé par le client , we generate it
    chemin = dossier / f"preuve-colis-{colis_id}-{uuid.uuid4().hex}{extension}"
    chemin.write_bytes(contenu)
    return str(chemin)


def supprimer_fichier(chemin: str) -> None:
    try:
        Path(chemin).unlink(missing_ok=True)
    except OSError:
        pass