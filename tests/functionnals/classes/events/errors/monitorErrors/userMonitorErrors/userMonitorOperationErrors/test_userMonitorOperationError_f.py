"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorOperationErrors.userMonitorOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorOperationError
    target = UserMonitorTarget()
