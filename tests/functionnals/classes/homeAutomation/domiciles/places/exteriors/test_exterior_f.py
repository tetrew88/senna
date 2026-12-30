"""extra import"""
import unittest

"""core imports"""
from globalValues import EXTERIOR_TYPES
from classes.homeAutomation.domiciles.places.exteriors.exterior import *

class PaintedTestExterior(Exterior):
    """
        example of mod: an exterior which knows the color of its fence
    """
    @property
    def color(self):
        return self.extraData.get("color", "")


class Test_exterior_f(unittest.TestCase):
    """
        functional testing class of the Exterior

            test scenarios:
                1. All the proposed types are accepted, a type written by the user too
                2. A exterior is sent to another computer: it is the same exterior
                3. A mod adds its own exterior
    """

    def test_functional_types(self):
        exterior = Exterior(readOnly=False)

        for placeType in EXTERIOR_TYPES + ["type d'un utilisateur"]:
            exterior.placeType = placeType
            assert exterior.have_type(placeType) == True
        assert len(set(EXTERIOR_TYPES)) == len(EXTERIOR_TYPES)

    def test_functional_sent_exterior(self):
        exterior = Exterior(placeName="jardin", placeType="garden", placeLength=20, placeWidth=10.5)
        received = Exterior.__init_from_bytes__(exterior.to_bytes())

        assert received == exterior
        assert (received.exteriorId, received.placeSurface) == (exterior.exteriorId, 210.0)

    def test_functional_exterior_of_a_mod(self):
        exterior = PaintedTestExterior(placeName="jardin", extraData={"color": "blue"})
        rebuilt = PaintedTestExterior.__init_from_dict__(exterior.to_dict())

        assert type(rebuilt) is PaintedTestExterior
        assert rebuilt.color == "blue"
