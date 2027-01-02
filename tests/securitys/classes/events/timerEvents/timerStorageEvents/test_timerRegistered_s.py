"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStorageEvents.timerRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerRegistered
    target = TimerTarget()
