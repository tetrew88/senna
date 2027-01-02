"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeComparisonEvents.childModeDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeDiffChecked
    target = ChildModeTarget()
