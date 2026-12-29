"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorOperationErrors.userMonitorOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorOperationError
    target = UserMonitorTarget()
