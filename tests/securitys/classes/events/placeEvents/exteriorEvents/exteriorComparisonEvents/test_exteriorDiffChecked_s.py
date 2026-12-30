"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorComparisonEvents.exteriorDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorDiffChecked
    target = ExteriorTarget()