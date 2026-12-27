"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolUnlocked
    target = ToolTarget()
