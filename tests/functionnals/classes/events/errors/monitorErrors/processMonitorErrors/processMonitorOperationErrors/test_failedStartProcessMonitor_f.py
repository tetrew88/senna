"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorOperationErrors.failedStartProcessMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartProcessMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartProcessMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStartProcessMonitor
    target = ProcessMonitorTarget()
