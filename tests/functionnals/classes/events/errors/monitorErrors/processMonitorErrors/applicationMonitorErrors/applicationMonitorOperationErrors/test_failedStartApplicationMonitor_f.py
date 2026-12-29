"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorOperationErrors.failedStartApplicationMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartApplicationMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartApplicationMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStartApplicationMonitor
    target = ApplicationMonitorTarget()
