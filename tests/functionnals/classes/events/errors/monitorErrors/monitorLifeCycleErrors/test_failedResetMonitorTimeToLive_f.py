"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorLifeCycleErrors.failedResetMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetMonitorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetMonitorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetMonitorTimeToLive
    target = MonitorTarget()
