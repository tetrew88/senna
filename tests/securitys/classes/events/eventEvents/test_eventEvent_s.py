"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventEvent
    target = EventTarget()
