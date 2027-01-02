"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeOperationEvents.childModeOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeOperationEvent
    target = ChildModeTarget()
