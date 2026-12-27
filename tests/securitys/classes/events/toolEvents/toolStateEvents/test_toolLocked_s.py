"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolLocked
    target = ToolTarget()
