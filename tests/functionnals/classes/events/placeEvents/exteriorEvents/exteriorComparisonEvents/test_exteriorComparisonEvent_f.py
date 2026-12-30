"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorComparisonEvents.exteriorComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorComparisonEvent
    target = ExteriorTarget()