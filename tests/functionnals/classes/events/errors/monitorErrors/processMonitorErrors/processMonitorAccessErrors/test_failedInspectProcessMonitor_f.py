"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorAccessErrors.failedInspectProcessMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectProcessMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectProcessMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectProcessMonitor
    target = ProcessMonitorTarget()
