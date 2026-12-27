"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolStateChanged
    target = ToolTarget()
