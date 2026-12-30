"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorComparisonEvents.exteriorDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorDiffChecked
    target = ExteriorTarget()