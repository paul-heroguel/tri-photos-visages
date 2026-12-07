from flask import Flask, render_template, request
import os
import shutil
import face_recognition

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
RESULT_FOLDER = "resultats"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)

known_faces = []
known_names = []
compteur_personnes = 1


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():
    photos = request.files.getlist("photos")

    for photo in photos:
        if photo.filename != "":
            chemin = os.path.join(UPLOAD_FOLDER, photo.filename)
            photo.save(chemin)

    traiter_photos()

    return render_template("result.html")


def trouver_personne(encoding):
    global compteur_personnes

    if len(known_faces) > 0:
        distances = face_recognition.face_distance(known_faces, encoding)
        meilleure_distance = min(distances)
        index = distances.argmin()

        print("Distance trouvée :", meilleure_distance)

        if meilleure_distance < 0.60:
            return known_names[index]

    nom = f"personne_{compteur_personnes}"
    compteur_personnes += 1

    known_faces.append(encoding)
    known_names.append(nom)

    return nom


def traiter_photos():
    for filename in os.listdir(UPLOAD_FOLDER):
        path = os.path.join(UPLOAD_FOLDER, filename)

        try:
            image = face_recognition.load_image_file(path)

            face_locations = face_recognition.face_locations(
                image,
                number_of_times_to_upsample=2,
                model="hog"
            )

            encodings = face_recognition.face_encodings(
                image,
                known_face_locations=face_locations,
                model="large"
            )

            if len(encodings) == 0:
                print("Aucun visage trouvé :", filename)
                continue

            personnes_deja_vues = []

            for encoding in encodings:
                personne = trouver_personne(encoding)

                if personne not in personnes_deja_vues:
                    dossier_personne = os.path.join(RESULT_FOLDER, personne)
                    os.makedirs(dossier_personne, exist_ok=True)

                    shutil.copy(path, os.path.join(dossier_personne, filename))
                    personnes_deja_vues.append(personne)

        except Exception as e:
            print("Erreur avec", filename, ":", e)


if __name__ == "__main__":
    app.run(debug=True)