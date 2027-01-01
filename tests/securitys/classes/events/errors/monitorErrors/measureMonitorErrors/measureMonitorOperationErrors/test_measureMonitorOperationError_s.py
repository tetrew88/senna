"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorOperationErrors.measureMonitorOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorOperationError
    target = MeasureMonitorTarget()