"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerLifeCycleErrors.timerLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerLifeCycleError
    target = TimerTarget()
