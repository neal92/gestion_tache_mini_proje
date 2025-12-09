from flask import Blueprint, request, jsonify, render_template, redirect, url_for, flash
from Gestion_Tâche.controleur.TacheControleur import TacheControleur

tache_bp = Blueprint('tache_bp', __name__)

@tache_bp.route('/')
def index():
    taches = TacheControleur.lire_taches()
    return render_template('index.html', taches=taches)

@tache_bp.route('/ajouter', methods=['GET', 'POST'])
def ajouter():
    if request.method == 'POST':
        titre = request.form['titre']
        description = request.form['description']
        tache = TacheControleur.creer_tache(titre, description)
        if tache:
            flash('Tâche ajoutée avec succès !')
            return redirect(url_for('tache_bp.index'))
        else:
            flash('Erreur lors de l\'ajout.')
    return render_template('ajouter.html')

@tache_bp.route('/modifier/<int:id>', methods=['GET', 'POST'])
def modifier(id):
    taches = TacheControleur.lire_taches()
    tache = next((t for t in taches if t.id == id), None)
    if not tache:
        flash('Tâche non trouvée.')
        return redirect(url_for('tache_bp.index'))
    if request.method == 'POST':
        titre = request.form.get('titre')
        description = request.form.get('description')
        status = request.form.get('status')
        if TacheControleur.modifier_tache(id, titre, description, status):
            flash('Tâche modifiée avec succès !')
            return redirect(url_for('tache_bp.index'))
        else:
            flash('Erreur lors de la modification.')
    return render_template('modifier.html', tache=tache)


@tache_bp.route('/supprimer/<int:id>', methods=['POST'])
def supprimer(id):
    if TacheControleur.supprimer_tache(id):
        flash('Tâche supprimée avec succès !')
    else:
        flash('Erreur lors de la suppression.')
    return redirect(url_for('tache_bp.index'))
    
