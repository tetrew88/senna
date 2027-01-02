"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerConformityChecked
    target = TimerTarget()
