"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedActivateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateEvent
    target = EventTarget()
