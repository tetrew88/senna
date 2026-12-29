"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorOperationErrors.failedCheckApplications import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckApplications_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckApplications

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckApplications
    target = ApplicationMonitorTarget()
