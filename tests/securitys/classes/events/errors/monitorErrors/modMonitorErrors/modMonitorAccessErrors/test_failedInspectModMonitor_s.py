"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorAccessErrors.failedInspectModMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectModMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectModMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectModMonitor
    target = ModMonitorTarget()
