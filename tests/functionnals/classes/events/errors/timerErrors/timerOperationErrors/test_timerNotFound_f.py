"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerOperationErrors.timerNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerNotFound
    target = TimerTarget()
