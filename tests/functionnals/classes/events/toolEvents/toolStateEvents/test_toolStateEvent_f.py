"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolStateEvent
    target = ToolTarget()
