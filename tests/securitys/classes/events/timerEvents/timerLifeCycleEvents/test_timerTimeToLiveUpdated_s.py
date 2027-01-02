"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerLifeCycleEvents.timerTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerTimeToLiveUpdated
    target = TimerTarget()
