"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerAttributeNotConform
    target = TimerTarget()
