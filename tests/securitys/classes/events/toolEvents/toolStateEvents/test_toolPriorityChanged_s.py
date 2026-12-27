"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolPriorityChanged
    target = ToolTarget()
