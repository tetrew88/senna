"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventLifeCycleErrors.failedDeleteEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeleteEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeleteEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeleteEvent
    target = EventTarget()
