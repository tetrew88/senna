"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeOperationEvents.childModeOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeOperationEvent
    target = ChildModeTarget()
