# 🍎 OpenCore EFI Bootloader (macos drive)

> **Dossier EFI OpenCore et partition de récupération macOS pour Hackintosh portable AMD Ryzen (APU)**, configuré avec accélération graphique matérielle `NootedRed`.

---

## 🎯 Cible Matérielle & Configuration

Ce dossier contient la configuration EFI OpenCore pour démarrer macOS sur un ordinateur portable équipé d'un processeur **AMD Ryzen avec carte graphique intégrée Radeon Vega** (ex: Lenovo ThinkPad / Lenovo V14) :
- **Bootloader** : OpenCore 1.0+ (UEFI x86_64).
- **Accélération Graphique iGPU** : `NootedRed.kext` (support des processeurs graphiques intégrés AMD Ryzen Raven Ridge, Picasso, Renoir, Lucienne, Cezanne, Barcelo).
- **Gestionnaire Système & Énergie** : `VirtualSMC.kext` + `AMDSata.kext` + `AppleMCEReporterDisabler.kext`.
- **Périphériques d'Entrée** : Clavier et touchpad gérés par `VoodooPS2Controller.kext` et `VoodooI2C.kext`.
- **Réseau Filaire** : `RealtekRTL8111.kext`.
- **Stockage** : `NVMeFix.kext` pour la gestion d'énergie des SSD NVMe.
- **Récupération Système** : `com.apple.recovery.boot/` contenant l'image de base pour l'installation réseau de macOS.

---

## 🏗️ Structure du Dossier

```
macos drive/
├── com.apple.recovery.boot/           # Image de démarrage et installateur en ligne macOS (BaseSystem)
├── EFI/
│   ├── BOOT/
│   │   └── BOOTx64.efi                # Point d'entrée standard UEFI
│   └── OC/
│       ├── ACPI/                      # Tables SSDT précompilées (SSDT-EC, SSDT-PLUG, SSDT-PNP...)
│       ├── Drivers/                   # Drivers UEFI (OpenRuntime.efi, HfsPlus.efi, ResetNvramEntry.efi)
│       ├── Kexts/                     # Pilotes noyau macOS (Lilu, NootedRed, VirtualSMC, AppleALC...)
│       ├── Resources/                 # Thèmes visuels et sons de démarrage OpenCanopy
│       ├── Tools/                     # Outils de diagnostic (CleanNvram.efi, OpenShell.efi)
│       ├── config.plist               # Fichier de configuration maître OpenCore
│       └── OpenCore.efi               # Moteur d'amorçage
├── Infos.txt                          # Notes de retours matériels (bugs Wi-Fi / Bluetooth / Son)
└── README.md                          # Documentation technique
```

---

## ⚠️ Diagnostic des Pannes & Bugs Identifiés (Extrait de `Infos.txt`)

Le fichier `Infos.txt` récapitule les points de blocage actuels sur la machine hôte :

1. **Crash / Non-fonctionnement du Wi-Fi** :
   - *Cause* : Les cartes Wi-Fi intégrées sur les PC portables AMD récents sont fréquemment des puces **Realtek** (RTL8821CE/RTL8822CE) ou **MediaTek** (MT7921/RZ608) pour lesquelles Apple ne fournit aucun pilote natif.
   - *Solution* : Remplacer physiquement la carte M.2 par une carte supportée (Intel AX200/AX210 avec `AirportItlwm.kext`, ou Broadcom BCM94360NG) ou utiliser une clé USB Wi-Fi / le partage de connexion USB via `HoRNDIS.kext` (déjà présent dans le dossier Kexts).
2. **Bluetooth Inopérant** :
   - *Cause* : Manque des extensions d'injection de firmware (`IntelBluetoothFirmware.kext` ou `BrcmPatchRAM`) et du commutateur `BlueToolFixup.kext` (indispensable sous macOS Monterey, Ventura et Sonoma).
3. **Audio Muet / Problème de Codec Son** :
   - *Cause* : `AppleALC.kext` est installé mais nécessite le bon identifiant de disposition (`layout-id`).
   - *Solution* : Tester différents arguments de démarrage dans `boot-args` (ex: `alcid=1`, `alcid=3`, `alcid=11`, `alcid=13` selon le codec Realtek ALC256 / ALC257 détecté).

---

## 🚀 Procédure de Déploiement sur Clé USB

1. Formater une clé USB en FAT32 avec table de partitionnement GPT.
2. Copier l'intégralité du dossier `EFI` à la racine de la partition EFI de la clé USB.
3. Copier le dossier `com.apple.recovery.boot` à la racine de la clé USB.
4. Dans le BIOS / UEFI du PC portable :
   - Désactiver : **Secure Boot**, **Fast Boot**, **CSM** (activer Pure UEFI).
   - Activer : **AHCI** pour les contrôleurs SATA.
5. Démarrer sur la clé USB en appuyant sur `F12` au démarrage du PC.

---

## 🤖 Guide de Reprise pour une IA

Si vous devez corriger ou adapter cette configuration EFI :
1. **Validation du `config.plist` avec `ocvalidate`** :
   - Télécharger la version correspondante d'OpenCore et exécuter `ocvalidate config.plist` pour corriger les clés dépréciées ou manquantes.
2. **Identification des Périphériques PCI** :
   - Sous Windows, exécuter `Get-PnpDevice` ou utiliser Device Manager pour récupérer les identifiants Vendor ID / Device ID exacts du chipset audio et de la carte Wi-Fi/BT.
3. **Mise à jour des Kexts** :
   - Vérifier que `Lilu.kext` et `NootedRed.kext` sont synchronisés sur leurs dernières versions Nightly pour assurer la compatibilité avec macOS Sonoma (14.x) et Sequoia (15.x).
