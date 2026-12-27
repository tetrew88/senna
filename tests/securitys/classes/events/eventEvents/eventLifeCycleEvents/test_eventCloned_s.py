"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventCloned
    target = EventTarget()
