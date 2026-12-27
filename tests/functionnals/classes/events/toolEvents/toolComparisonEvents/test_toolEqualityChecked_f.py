"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolComparisonEvents.toolEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolEqualityChecked
    target = ToolTarget()
