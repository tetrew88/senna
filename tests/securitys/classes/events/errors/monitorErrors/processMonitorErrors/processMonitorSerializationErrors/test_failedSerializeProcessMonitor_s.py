"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorSerializationErrors.failedSerializeProcessMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeProcessMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeProcessMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeProcessMonitor
    target = ProcessMonitorTarget()
