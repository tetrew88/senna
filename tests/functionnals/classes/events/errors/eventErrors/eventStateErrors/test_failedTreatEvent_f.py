"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedTreatEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedTreatEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedTreatEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedTreatEvent
    target = EventTarget()
