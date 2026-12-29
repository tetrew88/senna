"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorSerializationErrors.failedSerializeModMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeModMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeModMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeModMonitor
    target = ModMonitorTarget()
