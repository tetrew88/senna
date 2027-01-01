"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStorageErrors.measureHistoryStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryStorageError
    target = MeasureHistoryTarget()
