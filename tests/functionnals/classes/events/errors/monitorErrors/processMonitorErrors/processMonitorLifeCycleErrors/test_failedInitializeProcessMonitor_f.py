"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorLifeCycleErrors.failedInitializeProcessMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeProcessMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeProcessMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeProcessMonitor
    target = ProcessMonitorTarget()
