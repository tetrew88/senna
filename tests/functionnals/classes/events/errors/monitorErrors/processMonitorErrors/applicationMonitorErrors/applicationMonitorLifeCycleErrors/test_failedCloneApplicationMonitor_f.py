"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorLifeCycleErrors.failedCloneApplicationMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneApplicationMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneApplicationMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneApplicationMonitor
    target = ApplicationMonitorTarget()
