"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerTagsEvents.timerTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerTagsEvent
    target = TimerTarget()
