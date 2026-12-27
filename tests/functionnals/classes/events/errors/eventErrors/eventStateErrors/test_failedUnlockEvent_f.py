"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedUnlockEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockEvent
    target = EventTarget()
