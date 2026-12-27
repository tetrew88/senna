"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventLifeCycleErrors.failedCloneEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneEvent
    target = EventTarget()
