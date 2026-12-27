"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolComparisonEvents.toolDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolDiffChecked
    target = ToolTarget()
