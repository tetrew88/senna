"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerConformityChecked
    target = TimerTarget()
