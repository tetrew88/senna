"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerLifeCycleEvents.timerTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerTimeToLiveResetted
    target = TimerTarget()
