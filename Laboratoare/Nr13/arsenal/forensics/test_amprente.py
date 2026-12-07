import os

from arsenal.forensics.amprente import amprenta_fisier, amprente_lenes, scaneaza, tip

PROBE = os.path.join(os.path.dirname(__file__), "probe")


def test_tip_din_magic():
    assert tip(b"\x89PNG\r\n") == "PNG"
    assert tip(b"%PDF-1.4") == "PDF"
    assert tip(b"PK\x03\x04") == "ZIP"
    assert tip(b"text") == "necunoscut"
    assert tip(b"") == "necunoscut"


def test_amprenta_png():
    assert amprenta_fisier(os.path.join(PROBE, "imagine.png")) == {
        "nume": "imagine.png",
        "tip": "PNG",
        "sha256": "ea3a9848da7e6c1d",
    }


def test_scaneaza_toate():
    rezultat = scaneaza(PROBE)
    assert rezultat == [
        {"nume": "arhiva.zip", "tip": "ZIP", "sha256": "e026715077436f53"},
        {"nume": "imagine.png", "tip": "PNG", "sha256": "ea3a9848da7e6c1d"},
        {"nume": "note.txt", "tip": "necunoscut", "sha256": "27f8884260c60ec9"},
        {"nume": "raport.pdf", "tip": "PDF", "sha256": "9023842e09242e5d"},
    ]
    assert list(amprente_lenes(PROBE)) == rezultat
