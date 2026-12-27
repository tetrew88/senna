"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorOperationErrors.failedStopProcessMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStopProcessMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStopProcessMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStopProcessMonitor
    target = ProcessMonitorTarget()
