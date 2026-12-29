"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorAccessErrors.userMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorAccessDenied
    target = UserMonitorTarget()
