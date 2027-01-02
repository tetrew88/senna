"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerLifeCycleEvents.timerCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerCreated
    target = TimerTarget()
