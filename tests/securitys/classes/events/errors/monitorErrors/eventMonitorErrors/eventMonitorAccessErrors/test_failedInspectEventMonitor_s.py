"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorAccessErrors.failedInspectEventMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectEventMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectEventMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectEventMonitor
    target = EventMonitorTarget()
