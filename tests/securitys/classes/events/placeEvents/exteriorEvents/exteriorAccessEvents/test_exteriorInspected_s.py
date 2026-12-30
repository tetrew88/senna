"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorAccessEvents.exteriorInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorInspected
    target = ExteriorTarget()