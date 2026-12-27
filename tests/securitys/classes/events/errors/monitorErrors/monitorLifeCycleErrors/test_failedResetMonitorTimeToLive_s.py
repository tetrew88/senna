"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorLifeCycleErrors.failedResetMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetMonitorTimeToLive
    target = MonitorTarget()
