"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerAccessErrors.timerAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerAccessDenied
    target = TimerTarget()
