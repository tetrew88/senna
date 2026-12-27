"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStorageEvents.toolStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolStorageEvent
    target = ToolTarget()
