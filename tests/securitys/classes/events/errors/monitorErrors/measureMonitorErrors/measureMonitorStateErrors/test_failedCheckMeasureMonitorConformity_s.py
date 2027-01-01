"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.failedCheckMeasureMonitorConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckMeasureMonitorConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckMeasureMonitorConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckMeasureMonitorConformity
    target = MeasureMonitorTarget()