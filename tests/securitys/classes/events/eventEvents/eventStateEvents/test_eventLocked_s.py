"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventLocked
    target = EventTarget()
