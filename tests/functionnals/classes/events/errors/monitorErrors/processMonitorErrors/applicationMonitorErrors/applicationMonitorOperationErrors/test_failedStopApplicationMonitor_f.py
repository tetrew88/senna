"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorOperationErrors.failedStopApplicationMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStopApplicationMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStopApplicationMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStopApplicationMonitor
    target = ApplicationMonitorTarget()
