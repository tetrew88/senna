"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorLifeCycleErrors.failedUpdateProcessMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProcessMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProcessMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProcessMonitor
    target = ProcessMonitorTarget()
