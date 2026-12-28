# résumé de ce que le nettoyage a retiré
def quality_report(raw, clean):
    return {
        "received": len(raw),
        "kept": len(clean),
        "removed": len(raw) - len(clean),
        "missing": raw.isna().sum().to_dict(),
        "first_date": clean.index.min(),
        "last_date": clean.index.max(),
    }
