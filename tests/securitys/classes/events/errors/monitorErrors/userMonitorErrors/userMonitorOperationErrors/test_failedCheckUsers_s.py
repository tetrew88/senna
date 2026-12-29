"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorOperationErrors.failedCheckUsers import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckUsers_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckUsers

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckUsers
    target = UserMonitorTarget()
