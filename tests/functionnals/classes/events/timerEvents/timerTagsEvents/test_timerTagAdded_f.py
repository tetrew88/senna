"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerTagsEvents.timerTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerTagAdded
    target = TimerTarget()
