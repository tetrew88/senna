"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerTagsEvents.timerTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerTagRemoved
    target = TimerTarget()
