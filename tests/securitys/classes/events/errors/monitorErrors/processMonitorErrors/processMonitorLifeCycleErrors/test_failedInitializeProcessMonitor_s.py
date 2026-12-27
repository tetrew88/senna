"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorLifeCycleErrors.failedInitializeProcessMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeProcessMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeProcessMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeProcessMonitor
    target = ProcessMonitorTarget()
