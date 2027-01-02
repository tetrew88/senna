"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerOperationEvents.timerPaused import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerPaused_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerPaused

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerPaused
    target = TimerTarget()
