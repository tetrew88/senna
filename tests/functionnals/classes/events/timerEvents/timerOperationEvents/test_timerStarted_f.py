"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerOperationEvents.timerStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerStarted
    target = TimerTarget()
