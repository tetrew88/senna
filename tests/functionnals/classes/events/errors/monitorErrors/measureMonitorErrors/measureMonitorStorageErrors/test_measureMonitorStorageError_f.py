"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStorageErrors.measureMonitorStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorStorageError
    target = MeasureMonitorTarget()