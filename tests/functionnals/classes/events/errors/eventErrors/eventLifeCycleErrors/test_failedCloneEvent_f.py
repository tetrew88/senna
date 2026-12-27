"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventLifeCycleErrors.failedCloneEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneEvent
    target = EventTarget()
