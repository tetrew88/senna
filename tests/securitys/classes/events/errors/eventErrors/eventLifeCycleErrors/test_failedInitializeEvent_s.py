"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventLifeCycleErrors.failedInitializeEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeEvent
    target = EventTarget()
