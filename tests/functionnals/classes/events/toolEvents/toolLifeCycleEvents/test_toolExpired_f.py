"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolExpired
    target = ToolTarget()
