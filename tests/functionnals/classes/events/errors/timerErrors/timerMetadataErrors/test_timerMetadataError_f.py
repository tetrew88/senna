"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerMetadataErrors.timerMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerMetadataError
    target = TimerTarget()
