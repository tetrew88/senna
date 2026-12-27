"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolSerializationEvents.toolSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolSerializationEvent
    target = ToolTarget()
