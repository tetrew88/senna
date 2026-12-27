"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventLifeCycleErrors.failedDeleteEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeleteEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeleteEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeleteEvent
    target = EventTarget()
