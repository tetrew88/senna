"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorLifeCycleErrors.failedCreateApplicationMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateApplicationMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateApplicationMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateApplicationMonitor
    target = ApplicationMonitorTarget()
