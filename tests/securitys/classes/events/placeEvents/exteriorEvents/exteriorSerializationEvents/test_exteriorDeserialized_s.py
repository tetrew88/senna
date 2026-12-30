"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorSerializationEvents.exteriorDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorDeserialized
    target = ExteriorTarget()