"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerLifeCycleEvents.timerUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerUpdated
    target = TimerTarget()
