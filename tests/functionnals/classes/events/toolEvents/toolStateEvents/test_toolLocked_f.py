"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolLocked
    target = ToolTarget()
