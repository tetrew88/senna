"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerLifeCycleEvents.timerInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerInitialized
    target = TimerTarget()
