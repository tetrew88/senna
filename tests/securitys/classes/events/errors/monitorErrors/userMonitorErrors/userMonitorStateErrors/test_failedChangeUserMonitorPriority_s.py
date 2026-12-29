"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.failedChangeUserMonitorPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeUserMonitorPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeUserMonitorPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeUserMonitorPriority
    target = UserMonitorTarget()
