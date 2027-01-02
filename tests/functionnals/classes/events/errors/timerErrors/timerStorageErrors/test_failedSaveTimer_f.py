"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStorageErrors.failedSaveTimer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveTimer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveTimer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveTimer
    target = TimerTarget()
