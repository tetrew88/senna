"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerActivated
    target = TimerTarget()
