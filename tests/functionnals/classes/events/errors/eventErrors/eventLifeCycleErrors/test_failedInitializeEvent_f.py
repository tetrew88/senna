"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventLifeCycleErrors.failedInitializeEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeEvent
    target = EventTarget()
