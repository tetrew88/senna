"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerActivated
    target = TimerTarget()
