"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolPriorityChanged
    target = ToolTarget()
