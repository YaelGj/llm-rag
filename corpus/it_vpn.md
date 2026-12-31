# Accès VPN

Le VPN d'entreprise repose sur le client WireGuard, déployé automatiquement
sur les postes gérés.

## Connexion

1. Ouvrir le client depuis la barre des tâches.
2. Sélectionner le profil « SIEGE-PROD ».
3. S'authentifier avec le compte Active Directory et le code MFA.

## Pannes courantes

Erreur « handshake did not complete » : le poste n'est pas à l'heure. Vérifier
la synchronisation NTP, puis relancer le client.

Erreur « no route to host » : le pare-feu local bloque le port UDP 51820.

Le VPN est indisponible chaque mardi pendant une heure pour maintenance planifiée.

En cas d'échec persistant, ouvrir un ticket avec la catégorie « Réseau / VPN ».

## Accès depuis un poste personnel

L'accès VPN depuis un poste personnel est interdit. Seuls les postes gérés par
l'entreprise, disposant du chiffrement de disque et de l'antivirus centralisé,
sont autorisés à établir un tunnel.

## Débit et usage

La bande passante du concentrateur est partagée. Les usages non professionnels
lourds — streaming vidéo, téléchargement de gros volumes — dégradent la
connexion de tous et sont proscrits.

Le split tunneling est actif : seuls les flux à destination des réseaux
internes passent par le VPN. La navigation web ordinaire sort directement,
ce qui explique qu'une lenteur générale ne soit pas toujours imputable au VPN.

## Diagnostic avant ouverture de ticket

Avant d'ouvrir un ticket, joindre systématiquement :

1. La capture du message d'erreur exact
2. Le résultat de la commande de test de connectivité fournie dans la base de
   connaissance IT
3. L'heure précise de la tentative et le lieu de connexion

Sans ces trois éléments, le ticket est renvoyé au demandeur, ce qui allonge
le délai de résolution.

## Révocation

Un accès VPN est révoqué automatiquement après 90 jours sans connexion, et
immédiatement en cas de départ du salarié. La réactivation se demande par
ticket, avec validation du manager.
