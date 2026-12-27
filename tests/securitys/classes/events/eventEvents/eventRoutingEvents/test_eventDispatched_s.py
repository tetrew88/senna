"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventRoutingEvents.eventDispatched import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventDispatched_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventDispatched

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventDispatched
    target = EventTarget()
