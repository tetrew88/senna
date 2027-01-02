"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerOperationEvents.timerStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerStarted
    target = TimerTarget()
