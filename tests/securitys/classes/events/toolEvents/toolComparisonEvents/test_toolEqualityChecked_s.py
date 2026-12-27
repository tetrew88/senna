"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolComparisonEvents.toolEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolEqualityChecked
    target = ToolTarget()
