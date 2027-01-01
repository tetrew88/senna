"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStorageErrors.measureHistoryStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryStorageError
    target = MeasureHistoryTarget()
