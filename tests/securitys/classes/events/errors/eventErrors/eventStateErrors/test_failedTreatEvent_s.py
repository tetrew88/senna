"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedTreatEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedTreatEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedTreatEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedTreatEvent
    target = EventTarget()
