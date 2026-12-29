"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.failedDisableApplicationMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableApplicationMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableApplicationMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableApplicationMonitor
    target = ApplicationMonitorTarget()
