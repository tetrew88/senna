"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerLifeCycleEvents.timerExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerExpired
    target = TimerTarget()
