"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorLifeCycleErrors.failedCreateProcessMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateProcessMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateProcessMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateProcessMonitor
    target = ProcessMonitorTarget()
