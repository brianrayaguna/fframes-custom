"""Kurir membawa lentera. Gagang mendatar menembus kepalan di (.285, -.15, .46)."""
from pose import BAHU, POSE as ADA, pegang

GAGANG = (.285, -.15, .46)
_p, _jari, _punggung = pegang(GAGANG, (1, 0, 0), (0, -.35, -1), True, .10)
POSE = {
    "bawa": dict(ADA["lemas"], muka=((.10, -1, .02), (.02, 0, 1)), lengan={
        -1: ADA["lemas"]["lengan"][-1],
        1: (BAHU[1] + [(.205, -.03, .575, .055, .055), (.262, -.07, .53, .049, .049), (*_p, .042, .042)],
            tuple(_jari), tuple(_punggung), "genggam", True),
    }),
}
KOSTUM = {}
