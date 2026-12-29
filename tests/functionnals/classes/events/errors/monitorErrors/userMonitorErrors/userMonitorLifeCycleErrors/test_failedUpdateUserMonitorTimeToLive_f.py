"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorLifeCycleErrors.failedUpdateUserMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateUserMonitorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateUserMonitorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateUserMonitorTimeToLive
    target = UserMonitorTarget()
