"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedUntreatEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUntreatEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUntreatEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUntreatEvent
    target = EventTarget()
