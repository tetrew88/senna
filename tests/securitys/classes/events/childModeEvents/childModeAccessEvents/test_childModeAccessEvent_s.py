"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeAccessEvents.childModeAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeAccessEvent
    target = ChildModeTarget()
