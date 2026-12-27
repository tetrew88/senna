"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventAccessErrors.failedInspectEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectEvent
    target = EventTarget()
