"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorAccessErrors.failedInspectSystemMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectSystemMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectSystemMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectSystemMonitor
    target = SystemMonitorTarget()
