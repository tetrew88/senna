"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorLifeCycleErrors.failedUpdateProcessMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProcessMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProcessMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProcessMonitor
    target = ProcessMonitorTarget()
