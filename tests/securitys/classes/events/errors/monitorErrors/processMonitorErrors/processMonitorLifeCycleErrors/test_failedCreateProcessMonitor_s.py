"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorLifeCycleErrors.failedCreateProcessMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateProcessMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateProcessMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateProcessMonitor
    target = ProcessMonitorTarget()
