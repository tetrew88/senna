"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.failedActivateApplicationMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateApplicationMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateApplicationMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateApplicationMonitor
    target = ApplicationMonitorTarget()
