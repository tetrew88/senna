"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerOperationEvents.timerResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerResetted
    target = TimerTarget()
