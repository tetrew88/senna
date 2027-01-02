"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerMetadataErrors.timerMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerMetadataError
    target = TimerTarget()
