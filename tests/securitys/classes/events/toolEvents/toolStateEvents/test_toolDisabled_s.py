"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolDisabled
    target = ToolTarget()
