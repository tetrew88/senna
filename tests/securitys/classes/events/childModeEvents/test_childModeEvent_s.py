"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeEvent
    target = ChildModeTarget()
