import mysql.connector
from Gestion_Tâche.db.db_conn import connexion

class Tache:
    def __init__(self, id, titre, description, creation, status):
        self.id = id
        self.titre = titre
        self.description = description
        self.creation = creation
        self.status = status

    @staticmethod
    def get_all():
        conn = connexion()
        if not conn:
            return []
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT id, titre, description, creation, status FROM taches")
            rows = cursor.fetchall()
            return [Tache(row[0], row[1], row[2], row[3], row[4]) for row in rows]
        except mysql.connector.Error as e:
            print(f"Erreur DB: {e}")
            return []
        finally:
            conn.close()

    @staticmethod
    def create(titre, description):
        conn = connexion()
        if not conn:
            return None
        try:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO taches (titre, description, status) VALUES (%s, %s, %s)", (titre, description, "a faire"))
            conn.commit()
            new_id = cursor.lastrowid
            return Tache(new_id, titre, description, None, "a faire")
        except mysql.connector.Error as e:
            print(f"Erreur DB: {e}")
            return None
        finally:
            conn.close()

    @staticmethod
    def update(id, titre=None, description=None, status=None):
        conn = connexion()
        if not conn:
            return False
        try:
            cursor = conn.cursor()
            fields = []
            values = []
            if titre:
                fields.append("titre = %s")
                values.append(titre)
            if description:
                fields.append("description = %s")
                values.append(description)
            if status:
                fields.append("status = %s")
                values.append(status)
            if not fields:
                return False
            query = f"UPDATE taches SET {', '.join(fields)} WHERE id = %s"
            values.append(id)
            cursor.execute(query, values)
            conn.commit()
            return cursor.rowcount > 0
        except mysql.connector.Error as e:
            print(f"Erreur DB: {e}")
            return False
        finally:
            conn.close()

    @staticmethod
    def delete(id):
        conn = connexion()
        if not conn:
            return False
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM taches WHERE id = %s", (id,))
            conn.commit()
            return cursor.rowcount > 0
        except mysql.connector.Error as e:
            print(f"Erreur DB: {e}")
            return False
        finally:
            conn.close()