"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorError
    target = MeasureMonitorTarget()