"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerOperationEvents.timerFinished import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerFinished_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerFinished

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerFinished
    target = TimerTarget()
