"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedLockEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockEvent
    target = EventTarget()
