"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorLifeCycleErrors.userMonitorExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorExpiredError
    target = UserMonitorTarget()
