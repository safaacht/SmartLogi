"""Usage : python -m app.scripts.creer_gestionnaire --email admin@smartlogi.ma"""

import argparse
import getpass
import sys

from pydantic import ValidationError

import app.core.models_registry
from app.clients.dependencies import get_client_repository, get_client_service
from app.core.database import SessionLocal
from app.core.exceptions import SDMSException
from app.livreurs.dependencies import get_livreur_repository, get_livreur_service
from app.utilisateurs.dependencies import get_utilisateur_repository, get_utilisateur_service
from app.utilisateurs.models import RoleUtilisateur
from app.utilisateurs.schemas import UtilisateurCreate
from app.zones.dependencies import get_zone_repository, get_zone_service


def main() -> None:
    parser = argparse.ArgumentParser(description="Créer un gestionnaire")
    parser.add_argument("--email", required=True)
    email = parser.parse_args().email

    mot_de_passe = getpass.getpass("Mot de passe : ")
    if mot_de_passe != getpass.getpass("Confirmez le mot de passe : "):
        sys.exit("Les deux mots de passe sont différents")

    try:
        data = UtilisateurCreate(
            email=email, mot_de_passe=mot_de_passe, role=RoleUtilisateur.GESTIONNAIRE
        )
    except ValidationError as erreur:
        # On n'affiche que les messages, jamais la valeur saisie
        sys.exit("; ".join(f"{e['loc'][0]}: {e['msg']}" for e in erreur.errors()))

    with SessionLocal() as db:
        zones = get_zone_service(get_zone_repository(db))
        service = get_utilisateur_service(
            get_utilisateur_repository(db),
            get_client_service(get_client_repository(db)),
            get_livreur_service(get_livreur_repository(db), zones),
        )
        try:
            service.creer(data)
        except SDMSException as erreur:
            sys.exit(erreur.message)
    print(f"Gestionnaire {data.email.lower()} créé")


if __name__ == "__main__":
    main()
