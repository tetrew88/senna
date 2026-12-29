"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.userMonitorLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorLockedError
    target = UserMonitorTarget()
