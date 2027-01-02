"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerOperationEvents.timerResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerResetted
    target = TimerTarget()
