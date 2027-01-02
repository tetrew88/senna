"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeComparisonEvents.childModeDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeDiffChecked
    target = ChildModeTarget()
