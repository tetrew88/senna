"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.failedChangeMonitorPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeMonitorPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeMonitorPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeMonitorPriority
    target = MonitorTarget()
