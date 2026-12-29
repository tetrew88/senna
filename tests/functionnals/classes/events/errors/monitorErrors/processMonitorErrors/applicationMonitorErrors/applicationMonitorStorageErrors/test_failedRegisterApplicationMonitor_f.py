"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStorageErrors.failedRegisterApplicationMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterApplicationMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterApplicationMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterApplicationMonitor
    target = ApplicationMonitorTarget()
