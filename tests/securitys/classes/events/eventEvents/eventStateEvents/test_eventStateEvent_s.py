"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventStateEvent
    target = EventTarget()
