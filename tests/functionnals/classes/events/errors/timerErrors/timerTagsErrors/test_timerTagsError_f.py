"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerTagsErrors.timerTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerTagsError
    target = TimerTarget()
