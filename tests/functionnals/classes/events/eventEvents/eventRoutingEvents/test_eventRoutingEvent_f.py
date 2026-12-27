"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventRoutingEvents.eventRoutingEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventRoutingEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventRoutingEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventRoutingEvent
    target = EventTarget()
