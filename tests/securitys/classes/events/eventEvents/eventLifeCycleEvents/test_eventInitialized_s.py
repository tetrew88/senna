"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventInitialized
    target = EventTarget()
