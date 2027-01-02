"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeAccessEvents.childModeAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeAccessEvent
    target = ChildModeTarget()
