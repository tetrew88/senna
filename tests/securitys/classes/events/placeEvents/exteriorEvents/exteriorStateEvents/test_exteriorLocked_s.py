"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorLocked
    target = ExteriorTarget()