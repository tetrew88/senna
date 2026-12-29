"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorAccessErrors.failedInspectEventMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectEventMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectEventMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectEventMonitor
    target = EventMonitorTarget()
