"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorOperationErrors.failedCheckUsers import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckUsers_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckUsers

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckUsers
    target = UserMonitorTarget()
