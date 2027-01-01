"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorMetadataErrors.failedUpdateMeasureMonitorDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateMeasureMonitorDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateMeasureMonitorDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateMeasureMonitorDescription
    target = MeasureMonitorTarget()