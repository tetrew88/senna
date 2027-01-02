"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerDisabled
    target = TimerTarget()
