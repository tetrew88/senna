"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorAccessErrors.userMonitorAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorAccessError
    target = UserMonitorTarget()
