"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStorageErrors.failedLoadApplicationMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadApplicationMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadApplicationMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadApplicationMonitor
    target = ApplicationMonitorTarget()
