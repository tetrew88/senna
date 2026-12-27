"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolEvent
    target = ToolTarget()
