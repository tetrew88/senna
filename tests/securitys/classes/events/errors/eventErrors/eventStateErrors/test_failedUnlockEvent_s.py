"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedUnlockEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockEvent
    target = EventTarget()
