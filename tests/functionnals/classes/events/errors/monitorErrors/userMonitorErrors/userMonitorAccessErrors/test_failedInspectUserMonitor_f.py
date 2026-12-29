"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorAccessErrors.failedInspectUserMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectUserMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectUserMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectUserMonitor
    target = UserMonitorTarget()
