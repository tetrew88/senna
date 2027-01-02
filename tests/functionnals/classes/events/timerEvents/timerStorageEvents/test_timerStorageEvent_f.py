"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStorageEvents.timerStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerStorageEvent
    target = TimerTarget()
