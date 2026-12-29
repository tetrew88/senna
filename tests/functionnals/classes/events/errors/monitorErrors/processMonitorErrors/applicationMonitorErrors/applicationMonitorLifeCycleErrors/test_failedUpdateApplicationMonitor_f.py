"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorLifeCycleErrors.failedUpdateApplicationMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateApplicationMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateApplicationMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateApplicationMonitor
    target = ApplicationMonitorTarget()
