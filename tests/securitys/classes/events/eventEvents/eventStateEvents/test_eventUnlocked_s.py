"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventUnlocked
    target = EventTarget()
