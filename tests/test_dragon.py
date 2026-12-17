from dragon import MESSAGE_PAR_DEFAUT, construire_message, dessiner, main


def test_message_normal():
    assert construire_message("Salut") == "Salut"


def test_message_espaces_retires():
    assert construire_message("  Salut  ") == "Salut"


def test_message_vide():
    assert construire_message("") == MESSAGE_PAR_DEFAUT


def test_message_none():
    assert construire_message(None) == MESSAGE_PAR_DEFAUT


def test_dessin_contient_le_message():
    assert "Pipeline OK" in dessiner("Pipeline OK")


def test_dessin_par_defaut():
    assert MESSAGE_PAR_DEFAUT in dessiner()


def test_main_affiche_le_dragon(capsys):
    assert main(["Bonjour", "le", "dragon"]) == 0
    sortie = capsys.readouterr().out
    assert "Bonjour le dragon" in sortie
