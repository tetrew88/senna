"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.userMonitorInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorInactiveError
    target = UserMonitorTarget()
