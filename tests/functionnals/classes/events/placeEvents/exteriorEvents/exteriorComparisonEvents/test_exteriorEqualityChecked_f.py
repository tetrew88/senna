"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorComparisonEvents.exteriorEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorEqualityChecked
    target = ExteriorTarget()