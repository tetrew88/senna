"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorAccessErrors.failedInspectApplicationMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectApplicationMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectApplicationMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectApplicationMonitor
    target = ApplicationMonitorTarget()
