"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStorageEvents.timerStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerStorageEvent
    target = TimerTarget()
