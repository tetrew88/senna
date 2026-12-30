"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorSerializationEvents.exteriorSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorSerialized
    target = ExteriorTarget()