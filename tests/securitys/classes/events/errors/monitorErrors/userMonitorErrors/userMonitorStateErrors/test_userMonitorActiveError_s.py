"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.userMonitorActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorActiveError
    target = UserMonitorTarget()
