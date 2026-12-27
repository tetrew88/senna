"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventAccessEvents.eventChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventChecksumVerified
    target = EventTarget()
