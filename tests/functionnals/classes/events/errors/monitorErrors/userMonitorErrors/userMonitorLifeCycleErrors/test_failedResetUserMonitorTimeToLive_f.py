"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorLifeCycleErrors.failedResetUserMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetUserMonitorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetUserMonitorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetUserMonitorTimeToLive
    target = UserMonitorTarget()
