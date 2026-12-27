"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventSerializationEvents.eventSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventSerializationEvent
    target = EventTarget()
