"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerOperationEvents.timerPaused import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerPaused_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerPaused

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerPaused
    target = TimerTarget()
