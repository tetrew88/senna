"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeEvent
    target = ChildModeTarget()
