from rest_framework import status
from rest_framework.test import APITestCase

from .models import Patient


class PatientApiTests(APITestCase):
    """Tests de l'API /api/patients/ : chaque test repart d'une base vide."""

    def setUp(self):
        # Préparer : deux patients de départ
        self.awa = Patient.objects.create(nom="Koné", prenom="Awa", age=34, statut="actif")
        self.yao = Patient.objects.create(nom="Yao", prenom="Serge", age=58, statut="hospitalise")

    # ---------- /api/patients/ ----------

    def test_liste_des_patients(self):
        reponse = self.client.get("/api/patients/")

        self.assertEqual(reponse.status_code, status.HTTP_200_OK)
        self.assertEqual(len(reponse.data), 2)
        self.assertEqual(reponse.data[0]["nom"], "Koné")

    def test_creation_d_un_patient(self):
        donnees = {"nom": "Bamba", "prenom": "Issa", "age": 25, "statut": "actif"}

        reponse = self.client.post("/api/patients/", donnees, format="json")

        self.assertEqual(reponse.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Patient.objects.count(), 3)
        self.assertEqual(reponse.data["nom"], "Bamba")

    def test_creation_refusee_si_donnees_invalides(self):
        donnees = {"nom": "Test", "prenom": "X", "age": 200, "statut": "decede"}

        reponse = self.client.post("/api/patients/", donnees, format="json")

        self.assertEqual(reponse.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("age", reponse.data)
        self.assertIn("statut", reponse.data)
        self.assertEqual(Patient.objects.count(), 2)

    # ---------- /api/patients/<id>/ ----------

    def test_detail_d_un_patient(self):
        reponse = self.client.get(f"/api/patients/{self.yao.id}/")

        self.assertEqual(reponse.status_code, status.HTTP_200_OK)
        self.assertEqual(reponse.data["prenom"], "Serge")

    def test_patient_inconnu_renvoie_404(self):
        reponse = self.client.get("/api/patients/999/")

        self.assertEqual(reponse.status_code, status.HTTP_404_NOT_FOUND)

    def test_patch_modifie_seulement_les_champs_envoyes(self):
        reponse = self.client.patch(f"/api/patients/{self.yao.id}/", {"statut": "sorti"}, format="json")

        self.assertEqual(reponse.status_code, status.HTTP_200_OK)
        self.yao.refresh_from_db()
        self.assertEqual(self.yao.statut, "sorti")
        self.assertEqual(self.yao.age, 58)  # inchangé

    def test_put_exige_tous_les_champs(self):
        reponse = self.client.put(f"/api/patients/{self.yao.id}/", {"statut": "sorti"}, format="json")

        self.assertEqual(reponse.status_code, status.HTTP_400_BAD_REQUEST)

    def test_suppression_d_un_patient(self):
        reponse = self.client.delete(f"/api/patients/{self.awa.id}/")

        self.assertEqual(reponse.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Patient.objects.filter(id=self.awa.id).exists())
