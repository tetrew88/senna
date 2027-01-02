"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerNotConform
    target = TimerTarget()
