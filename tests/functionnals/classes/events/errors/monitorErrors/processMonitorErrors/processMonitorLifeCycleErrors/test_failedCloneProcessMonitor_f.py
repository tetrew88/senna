"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorLifeCycleErrors.failedCloneProcessMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneProcessMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneProcessMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneProcessMonitor
    target = ProcessMonitorTarget()
