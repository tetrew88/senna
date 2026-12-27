"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedDisableEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableEvent
    target = EventTarget()
