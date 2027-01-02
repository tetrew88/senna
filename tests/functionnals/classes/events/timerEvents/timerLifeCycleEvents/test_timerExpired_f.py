"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerLifeCycleEvents.timerExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerExpired
    target = TimerTarget()
