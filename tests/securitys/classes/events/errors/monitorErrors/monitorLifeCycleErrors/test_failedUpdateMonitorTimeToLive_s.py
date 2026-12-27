"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorLifeCycleErrors.failedUpdateMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateMonitorTimeToLive
    target = MonitorTarget()
