"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorSerializationErrors.failedDeserializeProcessMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeProcessMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeProcessMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeProcessMonitor
    target = ProcessMonitorTarget()
