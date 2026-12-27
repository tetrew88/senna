"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventAccessEvents.eventInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventInspected
    target = EventTarget()
