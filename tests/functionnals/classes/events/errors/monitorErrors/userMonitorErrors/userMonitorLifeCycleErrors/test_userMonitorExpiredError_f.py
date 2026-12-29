"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorLifeCycleErrors.userMonitorExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorExpiredError
    target = UserMonitorTarget()
