"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerPriorityChanged
    target = TimerTarget()
