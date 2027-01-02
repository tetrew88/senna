"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeSerializationEvents.childModeSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeSerializationEvent
    target = ChildModeTarget()
