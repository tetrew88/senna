"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerOperationEvents.timerFinished import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerFinished_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerFinished

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerFinished
    target = TimerTarget()
