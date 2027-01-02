"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerTagsEvents.timerTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerTagAdded
    target = TimerTarget()
