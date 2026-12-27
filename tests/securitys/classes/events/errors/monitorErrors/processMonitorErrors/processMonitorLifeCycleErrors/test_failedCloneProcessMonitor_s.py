"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorLifeCycleErrors.failedCloneProcessMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneProcessMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneProcessMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneProcessMonitor
    target = ProcessMonitorTarget()
