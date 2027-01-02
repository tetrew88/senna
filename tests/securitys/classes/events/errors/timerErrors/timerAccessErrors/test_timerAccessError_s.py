"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerAccessErrors.timerAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerAccessError
    target = TimerTarget()
