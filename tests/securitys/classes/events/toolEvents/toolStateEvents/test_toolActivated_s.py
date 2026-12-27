"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolActivated
    target = ToolTarget()
