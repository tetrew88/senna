"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStorageEvents.timerSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerSaved
    target = TimerTarget()
