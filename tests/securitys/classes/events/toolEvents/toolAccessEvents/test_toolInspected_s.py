"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolAccessEvents.toolInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolInspected
    target = ToolTarget()
