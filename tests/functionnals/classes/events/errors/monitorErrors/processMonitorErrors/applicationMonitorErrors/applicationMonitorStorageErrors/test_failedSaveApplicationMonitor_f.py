"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStorageErrors.failedSaveApplicationMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveApplicationMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveApplicationMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveApplicationMonitor
    target = ApplicationMonitorTarget()
