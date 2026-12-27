"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventLifeCycleErrors.failedCreateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateEvent
    target = EventTarget()
