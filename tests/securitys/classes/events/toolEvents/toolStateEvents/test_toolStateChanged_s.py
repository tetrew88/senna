"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolStateChanged
    target = ToolTarget()
