"""SkyFleet EU flight-phase classifier (EU upgrade for traffic-eu, MIT upstream)."""
from collections import Counter


def classify_phase(alt_ft, gs_kt, vs_fpm):
    """Classify one ADS-B state vector into a flight phase."""
    if alt_ft < 100 and gs_kt < 60:
        return "ground"
    if alt_ft <= 3000 and vs_fpm < -300:
        return "approach"
    if vs_fpm > 300:
        return "climb"
    if vs_fpm < -300:
        return "descent"
    return "cruise"


def summarize_track(samples):
    """Summarise a list of {alt_ft, gs_kt, vs_fpm} dicts."""
    if not samples:
        raise ValueError("samples must not be empty")
    phases = []
    for s in samples:
        for k in ("alt_ft", "gs_kt", "vs_fpm"):
            if k not in s:
                raise ValueError("missing key: %s" % k)
        phases.append(classify_phase(s["alt_ft"], s["gs_kt"], s["vs_fpm"]))
    transitions = sum(1 for a, b in zip(phases, phases[1:]) if a != b)
    return {
        "samples": len(samples),
        "min_alt_ft": min(s["alt_ft"] for s in samples),
        "max_alt_ft": max(s["alt_ft"] for s in samples),
        "phases": dict(Counter(phases)),
        "transitions": transitions,
        "phase_sequence": phases,
    }
