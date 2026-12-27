"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStorageErrors.failedSaveEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveEvent
    target = EventTarget()
