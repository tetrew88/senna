"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerLifeCycleEvents.timerCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerCloned
    target = TimerTarget()
