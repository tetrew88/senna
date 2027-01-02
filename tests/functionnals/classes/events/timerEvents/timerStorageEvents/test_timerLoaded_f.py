"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStorageEvents.timerLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerLoaded
    target = TimerTarget()
