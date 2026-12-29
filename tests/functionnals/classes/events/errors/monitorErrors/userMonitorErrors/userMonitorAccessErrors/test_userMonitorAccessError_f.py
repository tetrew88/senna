"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorAccessErrors.userMonitorAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorAccessError
    target = UserMonitorTarget()
