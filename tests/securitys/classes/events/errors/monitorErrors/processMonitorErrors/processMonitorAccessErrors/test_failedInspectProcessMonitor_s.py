"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorAccessErrors.failedInspectProcessMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectProcessMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectProcessMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectProcessMonitor
    target = ProcessMonitorTarget()
