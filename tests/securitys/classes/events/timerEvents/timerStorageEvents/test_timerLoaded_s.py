"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStorageEvents.timerLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerLoaded
    target = TimerTarget()
