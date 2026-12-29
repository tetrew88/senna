"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorOperationErrors.failedCheckApplications import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckApplications_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckApplications

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckApplications
    target = ApplicationMonitorTarget()
