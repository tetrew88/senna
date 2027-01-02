"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerTagsEvents.timerTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerTagsEvent
    target = TimerTarget()
