"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorLifeCycleErrors.failedInitializeApplicationMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeApplicationMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeApplicationMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeApplicationMonitor
    target = ApplicationMonitorTarget()
