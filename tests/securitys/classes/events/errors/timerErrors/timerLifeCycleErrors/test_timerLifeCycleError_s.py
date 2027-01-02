"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerLifeCycleErrors.timerLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerLifeCycleError
    target = TimerTarget()
