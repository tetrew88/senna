"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStorageErrors.failedUnregisterEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterEvent
    target = EventTarget()
