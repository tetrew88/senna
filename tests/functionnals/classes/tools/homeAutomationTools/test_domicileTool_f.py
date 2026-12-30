"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.domiciles.places.exteriors.exterior import Exterior
from classes.homeAutomation.domiciles.places.rooms.room import Room
from classes.tools.homeAutomationTools.domicileTool import *

class Test_domicileTool_f(unittest.TestCase):
    """
        functional testing class of the DomicileTool

            test list:
                every attribute of a domicile and of a room is seen
    """

    def test_scenario_every_attribute(self):
        domicile = Domicile(domicileName="Maison", domicilePlaces=[Room(placeName="Salon")])
        element = DomicileTool.get_element(domicile)

        for attributes, target in [(DOMICILE_CHANGES, 0), (PLACE_CHANGES, 1)]:
            for name, operation in attributes.items():
                changedDomicile = DomicileTool.build_domicile(element)
                instance = [changedDomicile, changedDomicile.domicilePlaces[0]][target]
                value = getattr(instance, name)
                setattr(instance, name, "text" if isinstance(value, str) else 3)
                changes = DomicileTool.compare_domiciles(domicile, changedDomicile)
                assert [(change["operation"], change["attributeName"]) for change in changes] == [(operation, name)]