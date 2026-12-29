"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorLifeCycleErrors.failedCreateApplicationMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateApplicationMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateApplicationMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateApplicationMonitor
    target = ApplicationMonitorTarget()
