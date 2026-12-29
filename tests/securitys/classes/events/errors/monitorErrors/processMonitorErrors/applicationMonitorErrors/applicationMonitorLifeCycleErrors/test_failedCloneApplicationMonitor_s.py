"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorLifeCycleErrors.failedCloneApplicationMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneApplicationMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneApplicationMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneApplicationMonitor
    target = ApplicationMonitorTarget()
