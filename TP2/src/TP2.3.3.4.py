#! /usr/bin/python3

# ROB – TP2.3.3.4 – Comportement du PWM sous charge CPU
# 1. Objectifs pédagogiques

# Nous allons maintenant vérifier expérimentalement l'un des principaux avantages du PWM matériel : 
# son indépendance vis-à-vis de la charge du processeur.

# C'est particulièrement important pour notre projet, 
# puisque le Raspberry devra simultanément acquérir des images, effectuer des traitements OpenCV, éventuellement exécuter des modèles d'intelligence artificielle et commander les deux servomoteurs.