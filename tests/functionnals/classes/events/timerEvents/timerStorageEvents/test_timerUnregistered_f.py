"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStorageEvents.timerUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerUnregistered
    target = TimerTarget()
