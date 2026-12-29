"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStorageErrors.failedUnregisterApplicationMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterApplicationMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterApplicationMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterApplicationMonitor
    target = ApplicationMonitorTarget()
