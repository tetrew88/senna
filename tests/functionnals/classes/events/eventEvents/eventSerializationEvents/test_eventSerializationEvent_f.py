"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventSerializationEvents.eventSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventSerializationEvent
    target = EventTarget()
