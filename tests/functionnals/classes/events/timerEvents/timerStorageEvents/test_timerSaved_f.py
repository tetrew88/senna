"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStorageEvents.timerSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerSaved
    target = TimerTarget()
