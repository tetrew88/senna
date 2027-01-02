"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerLifeCycleEvents.timerInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerInitialized
    target = TimerTarget()
