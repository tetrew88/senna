"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorOperationErrors.measureMonitorOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorOperationError
    target = MeasureMonitorTarget()