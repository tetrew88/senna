"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolExpired
    target = ToolTarget()
