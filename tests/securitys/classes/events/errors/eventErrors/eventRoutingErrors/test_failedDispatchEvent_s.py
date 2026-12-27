"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventRoutingErrors.failedDispatchEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDispatchEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDispatchEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDispatchEvent
    target = EventTarget()
