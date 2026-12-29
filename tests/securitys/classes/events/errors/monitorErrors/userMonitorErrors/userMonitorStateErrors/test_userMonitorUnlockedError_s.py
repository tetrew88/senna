"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.userMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorUnlockedError
    target = UserMonitorTarget()
