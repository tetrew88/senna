"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorMetadataErrors.failedUpdateMeasureMonitorDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateMeasureMonitorDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateMeasureMonitorDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateMeasureMonitorDescription
    target = MeasureMonitorTarget()