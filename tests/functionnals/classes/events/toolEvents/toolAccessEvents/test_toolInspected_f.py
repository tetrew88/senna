"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolAccessEvents.toolInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolInspected
    target = ToolTarget()
