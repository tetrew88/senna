"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerAccessEvents.timerInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerInspected
    target = TimerTarget()
