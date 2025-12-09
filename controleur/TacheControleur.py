from Gestion_Tâche.modele.Tache import Tache

class TacheControleur:

    @staticmethod
    def lire_taches():
        return Tache.get_all()

    @staticmethod
    def modifier_tache(id, titre=None, description=None, status=None):
        return Tache.update(id, titre, description, status)

    @staticmethod
    def supprimer_tache(id):
        return Tache.delete(id)

    @staticmethod
    def creer_tache(titre, description):
        return Tache.create(titre, description)
