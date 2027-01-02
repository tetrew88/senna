"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerLifeCycleEvents.timerCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerCreated
    target = TimerTarget()
