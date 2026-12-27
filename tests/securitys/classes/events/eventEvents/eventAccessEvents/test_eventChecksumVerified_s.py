"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventAccessEvents.eventChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventChecksumVerified
    target = EventTarget()
