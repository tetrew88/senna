"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerModificationDenied
    target = TimerTarget()
