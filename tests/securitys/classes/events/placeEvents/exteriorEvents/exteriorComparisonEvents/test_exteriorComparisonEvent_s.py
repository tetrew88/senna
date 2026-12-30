"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorComparisonEvents.exteriorComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorComparisonEvent
    target = ExteriorTarget()