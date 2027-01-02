"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerDisabled
    target = TimerTarget()
