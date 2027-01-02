"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStorageErrors.failedSaveTimer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveTimer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveTimer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveTimer
    target = TimerTarget()
