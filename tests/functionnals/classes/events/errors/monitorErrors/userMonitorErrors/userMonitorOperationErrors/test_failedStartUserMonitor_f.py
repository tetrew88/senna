"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorOperationErrors.failedStartUserMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartUserMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartUserMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStartUserMonitor
    target = UserMonitorTarget()
