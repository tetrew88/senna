"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerAttributeNotConform
    target = TimerTarget()
