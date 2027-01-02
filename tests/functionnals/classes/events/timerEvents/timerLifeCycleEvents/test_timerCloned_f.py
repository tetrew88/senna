"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerLifeCycleEvents.timerCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerCloned
    target = TimerTarget()
