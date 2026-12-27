"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStorageErrors.failedRegisterEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterEvent
    target = EventTarget()
