"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorAccessErrors.userMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorAccessDenied
    target = UserMonitorTarget()
