"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventExpired
    target = EventTarget()
