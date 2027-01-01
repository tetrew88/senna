"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorSerializationErrors.failedDeserializeMeasureMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeMeasureMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeMeasureMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeMeasureMonitor
    target = MeasureMonitorTarget()