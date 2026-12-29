"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorSerializationErrors.failedDeserializeModMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeModMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeModMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeModMonitor
    target = ModMonitorTarget()
