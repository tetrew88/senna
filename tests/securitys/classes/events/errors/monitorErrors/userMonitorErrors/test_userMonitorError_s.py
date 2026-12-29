"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorError
    target = UserMonitorTarget()
