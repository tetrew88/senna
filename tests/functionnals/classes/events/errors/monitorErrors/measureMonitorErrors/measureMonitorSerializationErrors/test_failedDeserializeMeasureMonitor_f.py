"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorSerializationErrors.failedDeserializeMeasureMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeMeasureMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeMeasureMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeMeasureMonitor
    target = MeasureMonitorTarget()