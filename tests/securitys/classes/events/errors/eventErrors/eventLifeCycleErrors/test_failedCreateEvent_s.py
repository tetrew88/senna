"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventLifeCycleErrors.failedCreateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateEvent
    target = EventTarget()
