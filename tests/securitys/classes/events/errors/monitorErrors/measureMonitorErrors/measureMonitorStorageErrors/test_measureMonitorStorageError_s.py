"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStorageErrors.measureMonitorStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorStorageError
    target = MeasureMonitorTarget()