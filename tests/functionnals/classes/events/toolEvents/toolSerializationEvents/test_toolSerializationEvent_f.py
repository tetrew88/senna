"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolSerializationEvents.toolSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolSerializationEvent
    target = ToolTarget()
