"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedDisableEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableEvent
    target = EventTarget()
