"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.failedDisableApplicationMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableApplicationMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableApplicationMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableApplicationMonitor
    target = ApplicationMonitorTarget()
