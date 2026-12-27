"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventSerializationEvents.eventSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventSerialized
    target = EventTarget()
