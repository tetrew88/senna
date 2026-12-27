"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventAccessErrors.failedInspectEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectEvent
    target = EventTarget()
