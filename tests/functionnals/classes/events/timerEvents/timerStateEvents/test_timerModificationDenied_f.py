"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerModificationDenied
    target = TimerTarget()
