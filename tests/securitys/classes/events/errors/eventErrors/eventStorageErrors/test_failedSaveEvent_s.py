"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStorageErrors.failedSaveEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveEvent
    target = EventTarget()
