"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventLifeCycleErrors.failedUpdateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEvent
    target = EventTarget()
