"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorSerializationErrors.failedDeserializeMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeMonitor
    target = MonitorTarget()
