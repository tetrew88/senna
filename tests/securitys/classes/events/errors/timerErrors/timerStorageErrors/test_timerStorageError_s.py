"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStorageErrors.timerStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerStorageError
    target = TimerTarget()
