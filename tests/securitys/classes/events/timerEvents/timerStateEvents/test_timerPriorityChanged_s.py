"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerPriorityChanged
    target = TimerTarget()
