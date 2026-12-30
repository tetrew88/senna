"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.domiciles.places.exteriors.exterior import Exterior
from classes.homeAutomation.domiciles.places.rooms.room import Room
from classes.tools.homeAutomationTools.domicileTool import *

class Test_domicileTool_s(unittest.TestCase):
    """
        security testing class of the DomicileTool

            test list:
                free values never in the changes
                element of another class
    """

    def test_security_free_values(self):
        oldDomicile = Domicile(domicileName="Maison")
        newDomicile = DomicileTool.build_domicile(DomicileTool.get_element(oldDomicile))
        newDomicile.description = "valeur-secrete"
        newDomicile.extraData = {"token": "jeton-secret"}
        text = str(DomicileTool.compare_domiciles(oldDomicile, newDomicile))
        assert "description" in text and "valeur-secrete" not in text and "jeton-secret" not in text

    def test_security_element_of_another_class(self):
        element = DomicileTool.get_element(Domicile(domicileName="Maison"))

        for name in ["Room", "MainClass", "__import__", 1, None]:
            assert DomicileTool.build_domicile({**element, "domicileClassesNames": [name]}) is None