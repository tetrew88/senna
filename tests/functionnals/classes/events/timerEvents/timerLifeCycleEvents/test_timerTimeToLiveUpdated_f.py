"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerLifeCycleEvents.timerTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerTimeToLiveUpdated
    target = TimerTarget()
