"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorSerializationErrors.failedSerializeMeasureMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeMeasureMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeMeasureMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeMeasureMonitor
    target = MeasureMonitorTarget()