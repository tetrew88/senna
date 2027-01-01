"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorMetadataErrors.failedUpdateMeasureMonitorSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateMeasureMonitorSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateMeasureMonitorSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateMeasureMonitorSourceName
    target = MeasureMonitorTarget()