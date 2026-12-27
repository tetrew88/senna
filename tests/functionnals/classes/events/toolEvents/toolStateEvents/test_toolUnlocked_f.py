"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolUnlocked
    target = ToolTarget()
