"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorLifeCycleErrors.failedInitializeApplicationMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeApplicationMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeApplicationMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeApplicationMonitor
    target = ApplicationMonitorTarget()
