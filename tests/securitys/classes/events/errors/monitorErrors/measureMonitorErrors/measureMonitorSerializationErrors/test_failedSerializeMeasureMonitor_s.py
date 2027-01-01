"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorSerializationErrors.failedSerializeMeasureMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeMeasureMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeMeasureMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeMeasureMonitor
    target = MeasureMonitorTarget()