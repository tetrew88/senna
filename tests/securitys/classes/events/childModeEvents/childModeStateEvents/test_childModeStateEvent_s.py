"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStateEvents.childModeStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeStateEvent
    target = ChildModeTarget()
