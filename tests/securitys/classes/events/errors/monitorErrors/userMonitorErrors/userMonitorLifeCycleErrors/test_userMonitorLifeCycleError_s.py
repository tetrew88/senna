"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorLifeCycleErrors.userMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorLifeCycleError
    target = UserMonitorTarget()
