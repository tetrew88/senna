"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComparisonEvents.systemDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemDiffChecked
    target = SystemTarget()
