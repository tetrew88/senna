"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorOperationErrors.failedStopUserMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStopUserMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStopUserMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStopUserMonitor
    target = UserMonitorTarget()
