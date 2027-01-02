"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerAccessErrors.timerAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerAccessDenied
    target = TimerTarget()
