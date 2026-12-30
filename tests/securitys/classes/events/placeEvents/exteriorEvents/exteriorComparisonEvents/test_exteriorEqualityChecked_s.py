"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorComparisonEvents.exteriorEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorEqualityChecked
    target = ExteriorTarget()