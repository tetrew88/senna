"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorAccessErrors.failedInspectApplicationMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectApplicationMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectApplicationMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectApplicationMonitor
    target = ApplicationMonitorTarget()
