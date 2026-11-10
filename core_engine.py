# -*- coding: utf-8 -*-
"""OpenCore EFI Builder & macOS Boot Diagnostics Engine"""
def validate_opencore_config(config_dict):
    errors = []
    booter = config_dict.get("Booter", {})
    kernel = config_dict.get("Kernel", {})
    if not kernel.get("Quirks"):
        errors.append("Kernel -> Quirks manquant ou incomplet")
    if not config_dict.get("PlatformInfo"):
        errors.append("PlatformInfo manquant : Generic SMBIOS requis")
    return {
        "is_valid": len(errors) == 0,
        "errors": errors,
        "status": "EFI Ready" if len(errors) == 0 else "Validation Failed"
    }
