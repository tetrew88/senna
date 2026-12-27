"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventRoutingEvents.eventRoutingEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventRoutingEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventRoutingEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventRoutingEvent
    target = EventTarget()
