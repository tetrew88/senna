"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStorageEvents.timerUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerUnregistered
    target = TimerTarget()
