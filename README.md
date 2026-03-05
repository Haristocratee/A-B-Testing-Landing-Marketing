# 🧪 A/B Testing Analysis : Old Page vs New Page

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Statsmodels](https://img.shields.io/badge/Statsmodels-000000?style=for-the-badge)

## 📌 Présentation du Projet
Ce projet analyse les résultats d'un test A/B mené sur un site e-commerce pour déterminer si une nouvelle page de destination (`new_page`) génère plus de conversions que l'ancienne (`old_page`). 

> **Spoiler Alert :** On ne déploie pas une page juste parce que le designer la trouve "cool". On utilise les maths.

---

## 🛠️ Méthodologie PACE

### 1. Planifier (Plan)
Nous avons défini une approche statistique rigoureuse avant d'ouvrir le dataset :
* **Objectif :** Comparer les taux de conversion des deux groupes.
* **Hypothèse Nulle ($H_0$) :** $p_{new} - p_{old} \le 0$ (La nouvelle page est inutile ou pire).
* **Hypothèse Alternative ($H_a$) :** $p_{new} - p_{old} > 0$ (La nouvelle page est une révolution).
* **Seuil de confiance ($\alpha$) :** 0.05.

### 2. Analyser (Analyze)
Le dataset contient **294 478 entrées**. Un nettoyage méticuleux a été nécessaire :
* **Data Hygiene :** Suppression des utilisateurs ayant été exposés aux deux versions (bugs d'assignation).
* **Dédoublonnage :** Un utilisateur = Un vote. Point final.
* **Stabilité Temporelle :** Analyse du `timestamp` pour vérifier qu'aucun événement externe n'a pollué les données.



### 3. Construire (Construct)
Utilisation d'un **Z-test de proportion** pour valider la significativité statistique. 
* Calcul des probabilités de conversion par groupe.
* Calcul du Z-score et de la P-value.

### 4. Exécuter (Execute)
Les résultats sont tombés :
* **Z-score :** `-1.1264`
* **P-value :** `0.8700`

---

## 📈 Conclusion & Recommandations
Avec une P-value de **0.87**, nous échouons lamentablement à rejeter l'hypothèse nulle. 

**Verdict :** La nouvelle page n'apporte aucune amélioration statistique. Pire, le Z-score négatif suggère une légère baisse (non significative) de performance. 

**Recommandation Business :** 1. **Ne pas déployer** la nouvelle page.
2. Économiser le budget de déploiement pour une itération plus profonde sur le tunnel de vente.
3. Rappeler poliment au Marketing que "plus de blanc" ne veut pas dire "plus de ventes".

---

## 📂 Structure du Repository
* `notebooks/` : Le cœur de l'analyse (Python).
* `data/` : Dataset brut et nettoyé.
* `README.md` : Ce que vous lisez actuellement (Bravo).

---
*Projet réalisé dans le cadre du certificat Google Advanced Data Analytics.*
