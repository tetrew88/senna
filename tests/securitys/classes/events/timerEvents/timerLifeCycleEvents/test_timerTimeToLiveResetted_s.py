"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerLifeCycleEvents.timerTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerTimeToLiveResetted
    target = TimerTarget()
