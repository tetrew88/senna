"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorSerializationErrors.failedSerializeMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeMonitor
    target = MonitorTarget()
