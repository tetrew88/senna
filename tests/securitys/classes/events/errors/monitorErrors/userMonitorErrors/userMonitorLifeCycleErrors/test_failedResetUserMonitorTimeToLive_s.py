"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorLifeCycleErrors.failedResetUserMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetUserMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetUserMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetUserMonitorTimeToLive
    target = UserMonitorTarget()
