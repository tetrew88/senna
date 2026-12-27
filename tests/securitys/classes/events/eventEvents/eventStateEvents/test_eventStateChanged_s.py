"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventStateChanged
    target = EventTarget()
