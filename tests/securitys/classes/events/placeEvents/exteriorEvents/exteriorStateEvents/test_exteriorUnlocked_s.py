"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorUnlocked
    target = ExteriorTarget()