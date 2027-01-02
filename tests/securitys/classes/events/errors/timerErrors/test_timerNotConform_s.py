"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerNotConform
    target = TimerTarget()
