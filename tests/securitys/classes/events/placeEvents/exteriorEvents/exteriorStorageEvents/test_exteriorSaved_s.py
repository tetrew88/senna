"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStorageEvents.exteriorSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorSaved
    target = ExteriorTarget()