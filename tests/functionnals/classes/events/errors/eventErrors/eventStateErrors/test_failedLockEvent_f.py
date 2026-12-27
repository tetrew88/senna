"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedLockEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockEvent
    target = EventTarget()
