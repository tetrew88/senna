"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventRoutingErrors.failedDispatchEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDispatchEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDispatchEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDispatchEvent
    target = EventTarget()
