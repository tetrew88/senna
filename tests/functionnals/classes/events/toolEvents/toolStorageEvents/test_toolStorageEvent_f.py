"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStorageEvents.toolStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolStorageEvent
    target = ToolTarget()
