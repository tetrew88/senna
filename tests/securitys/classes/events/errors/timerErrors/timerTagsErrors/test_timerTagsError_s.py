"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerTagsErrors.timerTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerTagsError
    target = TimerTarget()
