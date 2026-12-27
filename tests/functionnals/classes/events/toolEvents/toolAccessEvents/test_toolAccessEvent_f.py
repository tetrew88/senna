"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolAccessEvents.toolAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolAccessEvent
    target = ToolTarget()
