"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.measureMonitorInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorInactiveError
    target = MeasureMonitorTarget()