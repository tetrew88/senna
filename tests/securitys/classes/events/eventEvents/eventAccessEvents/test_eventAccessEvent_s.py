"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventAccessEvents.eventAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventAccessEvent
    target = EventTarget()
