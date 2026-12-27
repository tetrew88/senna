"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedActivateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateEvent
    target = EventTarget()
