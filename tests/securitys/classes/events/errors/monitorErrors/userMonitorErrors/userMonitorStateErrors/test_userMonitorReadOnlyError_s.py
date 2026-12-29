"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.userMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorReadOnlyError
    target = UserMonitorTarget()
