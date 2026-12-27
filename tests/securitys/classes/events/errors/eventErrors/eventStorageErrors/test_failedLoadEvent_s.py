"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStorageErrors.failedLoadEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadEvent
    target = EventTarget()
