"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.failedActivateApplicationMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateApplicationMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateApplicationMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateApplicationMonitor
    target = ApplicationMonitorTarget()
