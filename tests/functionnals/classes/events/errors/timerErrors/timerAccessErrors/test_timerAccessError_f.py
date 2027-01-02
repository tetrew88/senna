"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerAccessErrors.timerAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerAccessError
    target = TimerTarget()
