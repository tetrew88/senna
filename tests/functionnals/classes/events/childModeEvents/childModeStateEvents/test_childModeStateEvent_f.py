"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStateEvents.childModeStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeStateEvent
    target = ChildModeTarget()
