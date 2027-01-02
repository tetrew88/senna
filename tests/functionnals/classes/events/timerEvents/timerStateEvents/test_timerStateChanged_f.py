"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerStateChanged
    target = TimerTarget()
