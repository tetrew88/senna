"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStorageErrors.timerStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerStorageError
    target = TimerTarget()
