"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedUntreatEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUntreatEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUntreatEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUntreatEvent
    target = EventTarget()
