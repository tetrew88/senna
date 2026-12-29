"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStorageErrors.failedRegisterApplicationMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterApplicationMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterApplicationMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterApplicationMonitor
    target = ApplicationMonitorTarget()
